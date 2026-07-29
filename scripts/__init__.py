"""Scripts module for esports-fairness-scoring"""

from .hooks.lifecycle import (
    Hook,
    HookRegistry,
    HookContext,
    HookResult,
    HookType,
    HookPriority,
    get_hook_registry,
    register_default_hooks,
)

from .agent_execution import (
    AgentExecutionEngine,
    ExecutionContext,
    ExecutionMode,
    ExecutionStatus,
    SkillResult,
    create_execution_engine,
)

__all__ = [
    # Hooks
    "Hook",
    "HookRegistry",
    "HookContext",
    "HookResult",
    "HookType",
    "HookPriority",
    "get_hook_registry",
    "register_default_hooks",
    # Agent Execution
    "AgentExecutionEngine",
    "ExecutionContext",
    "ExecutionMode",
    "ExecutionStatus",
    "SkillResult",
    "create_execution_engine",
]
