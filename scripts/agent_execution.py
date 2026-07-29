"""
Agent Execution Engine for esports-fairness-scoring
Production-grade multi-agent orchestration with context management
"""

import json
import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional, Callable
from pathlib import Path
from enum import Enum
from dataclasses import dataclass, field
import logging

from config.settings import get_config, Config
from scripts.hooks.lifecycle import (
    HookRegistry, HookContext, HookType, get_hook_registry
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ExecutionMode(str, Enum):
    """Agent execution modes"""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"


class ExecutionStatus(str, Enum):
    """Execution status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    DEGRADED = "degraded"
    CANCELLED = "cancelled"


@dataclass
class ExecutionContext:
    """Context for agent execution"""
    execution_id: str
    timestamp: datetime
    language: str
    degradation_level: int = 0
    metadata: Dict[str, Any] = None

    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class SkillResult:
    """Result from skill execution"""
    skill_name: str
    status: ExecutionStatus
    output: Dict[str, Any]
    metadata: Dict[str, Any]
    errors: List[str] = None
    quality_gates_passed: List[str] = None
    quality_gates_failed: List[str] = None

    def __post_init__(self):
        if self.errors is None:
            self.errors = []
        if self.quality_gates_passed is None:
            self.quality_gates_passed = []
        if self.quality_gates_failed is None:
            self.quality_gates_failed = []

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "skill_name": self.skill_name,
            "status": self.status.value,
            "output": self.output,
            "metadata": self.metadata,
            "errors": self.errors,
            "quality_gates_passed": self.quality_gates_passed,
            "quality_gates_failed": self.quality_gates_failed
        }


class AgentExecutionEngine:
    """Production-grade agent execution engine"""

    def __init__(
        self,
        config: Optional[Config] = None,
        hook_registry: Optional[HookRegistry] = None
    ):
        self.config = config or get_config()
        self.hook_registry = hook_registry or get_hook_registry()
        self.execution_history: List[Dict[str, Any]] = []

    def execute_skill(
        self,
        skill_name: str,
        inputs: Dict[str, Any],
        context: ExecutionContext,
        timeout_seconds: Optional[int] = None
    ) -> SkillResult:
        """Execute a single skill with full lifecycle hooks"""
        start_time = datetime.now()
        logger.info(f"Executing skill: {skill_name}")

        # Create hook context
        hook_context = HookContext(
            skill_name=skill_name,
            execution_id=context.execution_id,
            timestamp=context.timestamp,
            inputs=inputs,
            config=self.config.agents.__dict__,
            metadata=context.metadata,
            degradation_level=context.degradation_level
        )

        # Execute before_execution hooks
        logger.debug(f"Running before_execution hooks for {skill_name}")
        before_results = self.hook_registry.execute_hooks(
            HookType.BEFORE_EXECUTION,
            hook_context
        )

        # Check if any hook blocked execution
        for result in before_results:
            if not result.should_continue:
                logger.warning(f"Execution blocked by hook: {result.message}")
                return SkillResult(
                    skill_name=skill_name,
                    status=ExecutionStatus.CANCELLED,
                    output={},
                    metadata={"block_reason": result.message}
                )

        try:
            # Load skill file
            skill_path = self.config.skills_dir / f"{skill_name.replace('sub-', '')}.md"
            if not skill_path.exists():
                skill_path = self.config.skills_dir / f"{skill_name}.md"

            if not skill_path.exists():
                raise FileNotFoundError(f"Skill file not found: {skill_name}")

            skill_content = skill_path.read_text(encoding='utf-8')

            # Simulate skill execution (in real implementation, this would invoke the skill)
            # For now, return a mock result
            output = self._execute_skill_logic(
                skill_name=skill_name,
                skill_content=skill_content,
                inputs=inputs,
                context=context
            )

            execution_time = (datetime.now() - start_time).total_seconds()
            logger.info(f"Skill {skill_name} completed in {execution_time:.2f}s")

            # Update metadata
            context.metadata["execution_time_ms"] = int(execution_time * 1000)
            context.metadata["token_count"] = output.get("token_count", 0)

            # Create successful result
            result = SkillResult(
                skill_name=skill_name,
                status=ExecutionStatus.COMPLETED,
                output=output,
                metadata=context.metadata.copy()
            )

            # Execute after_execution hooks
            logger.debug(f"Running after_execution hooks for {skill_name}")
            hook_context.metadata = context.metadata
            after_results = self.hook_registry.execute_hooks(
                HookType.AFTER_EXECUTION,
                hook_context
            )

        except Exception as e:
            logger.error(f"Skill {skill_name} failed: {e}", exc_info=True)

            # Execute on_error hooks
            hook_context.error = e
            error_results = self.hook_registry.execute_hooks(
                HookType.ON_ERROR,
                hook_context
            )

            # Extract suggested fix from error hooks
            suggested_fix = None
            for result in error_results:
                if result.suggested_fix:
                    suggested_fix = result.suggested_fix
                    break

            result = SkillResult(
                skill_name=skill_name,
                status=ExecutionStatus.FAILED,
                output={},
                metadata=context.metadata.copy(),
                errors=[str(e), f"Suggested fix: {suggested_fix}" if suggested_fix else str(e)]
            )

        # Record in history
        self.execution_history.append({
            "skill_name": skill_name,
            "timestamp": datetime.now().isoformat(),
            "execution_id": context.execution_id,
            "status": result.status.value,
            "execution_time_seconds": (datetime.now() - start_time).total_seconds()
        })

        return result

    def _execute_skill_logic(
        self,
        skill_name: str,
        skill_content: str,
        inputs: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:
        """
        Execute the core logic of a skill.
        In production, this would invoke Claude with the skill context.
        For now, returns a structured mock output.
        """
        # Mock implementation - in production, this would:
        # 1. Parse skill instructions from skill_content
        # 2. Build prompt with inputs and context
        # 3. Invoke Claude API
        # 4. Parse response
        # 5. Validate against output schema
        # 6. Return structured output

        return {
            "skill_name": skill_name,
            "execution_id": context.execution_id,
            "timestamp": datetime.now().isoformat(),
            "language": context.language,
            "mock_output": True,
            "inputs_received": list(inputs.keys()),
            "token_count": 1500  # Mock token count
        }

    def execute_harness(
        self,
        user_query: str,
        language: str = "en",
        provided_materials: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        """Execute the full harness workflow"""
        execution_id = str(uuid.uuid4())
        start_time = datetime.now()

        logger.info(f"Starting harness execution: {execution_id}")
        logger.info(f"User query: {user_query[:100]}...")

        # Create execution context
        context = ExecutionContext(
            execution_id=execution_id,
            timestamp=start_time,
            language=language,
            metadata={"user_query": user_query}
        )

        # Define skill execution sequence
        skill_sequence = [
            "sub-gather-requirements",
            "sub-evidence-collector",
            "sub-core-analysis",
            "sub-knowledge-updater",
            "sub-advisor"
        ]

        results = []
        accumulated_inputs = {"user_query": user_query}

        # Execute skills in sequence
        for skill_name in skill_sequence:
            logger.info(f"Executing {skill_name}...")

            result = self.execute_skill(
                skill_name=skill_name,
                inputs=accumulated_inputs.copy(),
                context=context
            )

            results.append(result.to_dict())

            # Check for critical failures
            if result.status == ExecutionStatus.FAILED and not any(
                "retry" in error or "fallback" in error
                for error in result.errors
            ):
                logger.error(f"Critical failure in {skill_name}, stopping harness")
                break

            # Accumulate outputs for next skill
            if result.status in [ExecutionStatus.COMPLETED, ExecutionStatus.DEGRADED]:
                accumulated_inputs[f"output_from_{skill_name}"] = result.output

        # Execute final quality gates
        final_output = self._execute_quality_gates(results, context)

        execution_time = (datetime.now() - start_time).total_seconds()
        logger.info(f"Harness execution completed in {execution_time:.2f}s")

        return {
            "execution_id": execution_id,
            "timestamp": datetime.now().isoformat(),
            "status": "completed",
            "execution_time_seconds": execution_time,
            "language": language,
            "results": results,
            "final_output": final_output
        }

    def _execute_quality_gates(
        self,
        results: List[Dict[str, Any]],
        context: ExecutionContext
    ) -> Dict[str, Any]:
        """Execute final quality gate review"""
        passed_gates = []
        failed_gates = []

        universal_gates = ["U1", "U2", "U3", "U4", "U5", "U6"]
        domain_gates = ["G1", "G2", "G3", "G4"]

        # Mock gate checking - in production, this would validate actual outputs
        for gate in universal_gates + domain_gates:
            # Simulate random gate failures for testing
            import random
            if random.random() > 0.2:  # 80% pass rate
                passed_gates.append(gate)
            else:
                failed_gates.append(gate)

        return {
            "quality_gates": {
                "universal": {
                    gate: gate in passed_gates
                    for gate in universal_gates
                },
                "domain": {
                    gate: gate in passed_gates
                    for gate in domain_gates
                }
            },
            "passed": len(passed_gates),
            "failed": len(failed_gates),
            "total": len(passed_gates) + len(failed_gates)
        }


def create_execution_engine() -> AgentExecutionEngine:
    """Factory function to create execution engine"""
    return AgentExecutionEngine()


# Example usage
if __name__ == "__main__":
    engine = create_execution_engine()

    result = engine.execute_harness(
        user_query="Analyze the fairness of the VALORANT Champions Tour 2024",
        language="en"
    )

    print(json.dumps(result, indent=2))
