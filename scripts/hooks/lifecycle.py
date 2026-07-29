"""
Lifecycle Hooks System for esports-fairness-scoring
Production-grade hooks for agent lifecycle management
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Any, Callable, Dict, List, Optional
from datetime import datetime
import json
import logging
import traceback
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class HookType(str, Enum):
    """Hook types in the execution lifecycle"""
    BEFORE_EXECUTION = "before_execution"
    AFTER_EXECUTION = "after_execution"
    ON_ERROR = "on_error"
    ON_QUALITY_GATE_FAILURE = "on_quality_gate_failure"


class HookPriority(int, Enum):
    """Hook execution priority (lower = earlier)"""
    CRITICAL = 0
    HIGH = 25
    NORMAL = 50
    LOW = 75
    BACKGROUND = 100


@dataclass
class HookContext:
    """Context passed to hooks"""
    skill_name: str
    execution_id: str
    timestamp: datetime
    inputs: Dict[str, Any]
    config: Dict[str, Any]
    metadata: Dict[str, Any]
    degradation_level: int = 0
    error: Optional[Exception] = None
    quality_gate: Optional[str] = None


@dataclass
class HookResult:
    """Result returned by hooks"""
    success: bool
    message: str
    data: Dict[str, Any]
    should_continue: bool = True
    suggested_fix: Optional[str] = None


class Hook(ABC):
    """Abstract base class for lifecycle hooks"""

    def __init__(
        self,
        name: str,
        hook_type: HookType,
        priority: HookPriority = HookPriority.NORMAL,
        async_execution: bool = False,
        enabled: bool = True
    ):
        self.name = name
        self.hook_type = hook_type
        self.priority = priority
        self.async_execution = async_execution
        self.enabled = enabled

    @abstractmethod
    def execute(self, context: HookContext) -> HookResult:
        """Execute the hook logic"""
        pass

    def __repr__(self) -> str:
        return f"Hook(name={self.name}, type={self.hook_type}, priority={self.priority})"


class HookRegistry:
    """Registry for managing lifecycle hooks"""

    def __init__(self):
        self._hooks: Dict[HookType, List[Hook]] = {
            HookType.BEFORE_EXECUTION: [],
            HookType.AFTER_EXECUTION: [],
            HookType.ON_ERROR: [],
            HookType.ON_QUALITY_GATE_FAILURE: []
        }

    def register(self, hook: Hook) -> None:
        """Register a hook"""
        if not hook.enabled:
            logger.debug(f"Hook {hook.name} is disabled, skipping registration")
            return

        self._hooks[hook.hook_type].append(hook)
        # Sort by priority (lower = earlier)
        self._hooks[hook.hook_type].sort(key=lambda h: h.priority)
        logger.info(f"Registered hook: {hook}")

    def unregister(self, hook_name: str, hook_type: HookType) -> None:
        """Unregister a hook by name and type"""
        self._hooks[hook_type] = [
            h for h in self._hooks[hook_type] if h.name != hook_name
        ]
        logger.info(f"Unregistered hook: {hook_name} from {hook_type}")

    def execute_hooks(
        self,
        hook_type: HookType,
        context: HookContext
    ) -> List[HookResult]:
        """Execute all hooks of a given type"""
        results = []
        hooks = self._hooks.get(hook_type, [])

        for hook in hooks:
            try:
                logger.debug(f"Executing hook: {hook}")
                result = hook.execute(context)
                results.append(result)

                # Check if hook requests execution stop
                if not result.should_continue:
                    logger.warning(
                        f"Hook {hook.name} requested execution stop: {result.message}"
                    )
                    break

            except Exception as e:
                logger.error(f"Hook {hook.name} failed: {e}", exc_info=True)
                results.append(HookResult(
                    success=False,
                    message=f"Hook execution failed: {str(e)}",
                    data={"error": str(e), "traceback": traceback.format_exc()},
                    should_continue=True  # Continue on hook failure
                ))

        return results

    def list_hooks(self, hook_type: Optional[HookType] = None) -> List[Hook]:
        """List registered hooks, optionally filtered by type"""
        if hook_type:
            return self._hooks.get(hook_type, [])
        return [h for hooks in self._hooks.values() for h in hooks]


# Global hook registry
_hook_registry: Optional[HookRegistry] = None


def get_hook_registry() -> HookRegistry:
    """Get the global hook registry"""
    global _hook_registry
    if _hook_registry is None:
        _hook_registry = HookRegistry()
    return _hook_registry


# Built-in hooks

class InputValidationHook(Hook):
    """Validate input schemas before skill execution"""

    def __init__(self):
        super().__init__(
            name="input_validation",
            hook_type=HookType.BEFORE_EXECUTION,
            priority=HookPriority.CRITICAL
        )

    def execute(self, context: HookContext) -> HookResult:
        """Validate input against schema"""
        try:
            # Basic validation: check required fields
            if "inputs" not in context.inputs:
                return HookResult(
                    success=False,
                    message="Missing 'inputs' field in context",
                    data={},
                    should_continue=False
                )

            # Add more schema validation as needed
            return HookResult(
                success=True,
                message="Input validation passed",
                data={}
            )

        except Exception as e:
            return HookResult(
                success=False,
                message=f"Input validation failed: {str(e)}",
                data={"error": str(e)},
                should_continue=False
            )


class DependencyCheckHook(Hook):
    """Check that skill dependencies are available"""

    def __init__(self):
        super().__init__(
            name="dependency_check",
            hook_type=HookType.BEFORE_EXECUTION,
            priority=HookPriority.HIGH
        )

    def execute(self, context: HookContext) -> HookResult:
        """Check dependencies"""
        try:
            skill_name = context.skill_name

            # Check if previous skill outputs are available
            if "dependencies" in context.config:
                for dep in context.config["dependencies"]:
                    if dep not in context.inputs.get("from_previous_skills", {}):
                        return HookResult(
                            success=False,
                            message=f"Missing dependency: {dep}",
                            data={"missing_dependency": dep},
                            should_continue=False
                        )

            return HookResult(
                success=True,
                message="Dependency check passed",
                data={}
            )

        except Exception as e:
            return HookResult(
                success=False,
                message=f"Dependency check failed: {str(e)}",
                data={"error": str(e)},
                should_continue=True  # Continue to let skill handle it
            )


class MetricsCollectionHook(Hook):
    """Collect execution metrics after skill execution"""

    def __init__(self):
        super().__init__(
            name="metrics_collection",
            hook_type=HookType.AFTER_EXECUTION,
            priority=HookPriority.LOW
        )

    def execute(self, context: HookContext) -> HookResult:
        """Collect and log metrics"""
        try:
            metrics = {
                "skill_name": context.skill_name,
                "execution_id": context.execution_id,
                "timestamp": context.timestamp.isoformat(),
                "degradation_level": context.degradation_level
            }

            # Add token usage if available
            if "token_count" in context.metadata:
                metrics["token_count"] = context.metadata["token_count"]

            # Add execution time if available
            if "execution_time_ms" in context.metadata:
                metrics["execution_time_ms"] = context.metadata["execution_time_ms"]

            # Log metrics
            logger.info(f"Execution metrics: {json.dumps(metrics)}")

            # Optionally write to metrics file
            metrics_dir = Path("logs/metrics")
            metrics_dir.mkdir(parents=True, exist_ok=True)
            metrics_file = metrics_dir / f"{context.execution_id}.json"
            with open(metrics_file, 'w') as f:
                json.dump(metrics, f, indent=2)

            return HookResult(
                success=True,
                message="Metrics collected",
                data=metrics
            )

        except Exception as e:
            return HookResult(
                success=False,
                message=f"Metrics collection failed: {str(e)}",
                data={"error": str(e)},
                should_continue=True
            )


class ErrorRecoveryHook(Hook):
    """Attempt error recovery when skill execution fails"""

    def __init__(self):
        super().__init__(
            name="error_recovery",
            hook_type=HookType.ON_ERROR,
            priority=HookPriority.CRITICAL
        )

    def execute(self, context: HookContext) -> HookResult:
        """Attempt error recovery"""
        try:
            if context.error is None:
                return HookResult(
                    success=True,
                    message="No error to recover from",
                    data={}
                )

            error_type = type(context.error).__name__
            error_message = str(context.error)

            # Recovery strategies based on error type
            recovery_strategies = {
                "TimeoutError": "reduce_timeout|retry",
                "ValueError": "validate_inputs|request_confirmation",
                "KeyError": "check_data_availability|use_fallback",
                "ConnectionError": "retry_alternate_source|degrade",
                "ValidationError": "fix_schema|retry"
            }

            strategy = recovery_strategies.get(
                error_type,
                "log_error|continue_with_limitation"
            )

            logger.warning(
                f"Error in {context.skill_name}: {error_type}: {error_message}. "
                f"Recovery strategy: {strategy}"
            )

            return HookResult(
                success=True,
                message=f"Error recovery attempted: {strategy}",
                data={
                    "error_type": error_type,
                    "error_message": error_message,
                    "recovery_strategy": strategy
                },
                should_continue=True,
                suggested_fix=strategy
            )

        except Exception as e:
            return HookResult(
                success=False,
                message=f"Error recovery failed: {str(e)}",
                data={"original_error": str(context.error), "recovery_error": str(e)},
                should_continue=True
            )


class QualityGateAutoFixHook(Hook):
    """Attempt automatic fixes for quality gate failures"""

    def __init__(self):
        super().__init__(
            name="quality_gate_autofix",
            hook_type=HookType.ON_QUALITY_GATE_FAILURE,
            priority=HookPriority.HIGH
        )

    def execute(self, context: HookContext) -> HookResult:
        """Attempt quality gate auto-fix"""
        try:
            gate_name = context.quality_gate
            if gate_name is None:
                return HookResult(
                    success=False,
                    message="No gate name provided",
                    data={}
                )

            # Auto-fix strategies for each gate
            fix_strategies = {
                "U1": "fetch_from_knowledge_base|append_sources",
                "U2": "prepend_disclosure|block_until_present",
                "U3": "annotate_source_tiers|tag_sources",
                "U4": "translate_output|redetect_language",
                "U5": "reformat_to_template|check_sections",
                "U6": "flag_unsupported_claims|mark_judgment",
                "G1": "score_fairness_dimensions",
                "G2": "assess_integrity_risks",
                "G3": "address_dispute_incentives",
                "G4": "score_inclusion"
            }

            strategy = fix_strategies.get(gate_name, "log_failure|flag_limitation")

            logger.info(f"Quality gate {gate_name} failed. Auto-fix: {strategy}")

            return HookResult(
                success=True,
                message=f"Auto-fix attempted for gate {gate_name}",
                data={
                    "gate": gate_name,
                    "fix_strategy": strategy
                },
                should_continue=True,
                suggested_fix=strategy
            )

        except Exception as e:
            return HookResult(
                success=False,
                message=f"Auto-fix failed: {str(e)}",
                data={"error": str(e)},
                should_continue=True
            )


def register_default_hooks(registry: Optional[HookRegistry] = None) -> None:
    """Register all built-in hooks"""
    if registry is None:
        registry = get_hook_registry()

    registry.register(InputValidationHook())
    registry.register(DependencyCheckHook())
    registry.register(MetricsCollectionHook())
    registry.register(ErrorRecoveryHook())
    registry.register(QualityGateAutoFixHook())


# Initialize default hooks on import
register_default_hooks()
