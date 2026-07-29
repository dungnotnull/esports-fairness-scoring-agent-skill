"""
Configuration Management for esports-fairness-scoring
Production-grade type-safe configuration with environment variable support
"""

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Any
import os
from datetime import timedelta


class LogLevel(str, Enum):
    """Structured logging levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LLMProvider(str, Enum):
    """Supported LLM providers"""
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    GOOGLE = "google"
    AZURE = "azure"


@dataclass
class CrawlConfig:
    """Knowledge crawl pipeline configuration"""
    enabled: bool = True
    weekly_academic_cron: str = "0 8 * * 1"  # Mondays 8:00 AM
    daily_news_cron: str = "0 7 * * *"     # Daily 7:00 AM
    arxiv_categories: List[str] = field(default_factory=lambda: [
        "cs.AI", "cs.GT", "cs.CY"  # AI, Game Theory, Cyberculture
    ])
    semantic_scholar_keywords: List[str] = field(default_factory=lambda: [
        "esports integrity", "tournament fairness", "match-fixing detection",
        "competitive gaming", "esports governance"
    ])
    rss_feeds: List[str] = field(default_factory=list)
    scoring_weights: Dict[str, float] = field(default_factory=lambda: {
        "recency": 0.4,
        "relevance": 0.4,
        "citations": 0.2
    })
    max_entries_per_crawl: int = 50
    dedup_enabled: bool = True


@dataclass
class LLMConfig:
    """LLM configuration for agent execution"""
    provider: LLMProvider = LLMProvider.ANTHROPIC
    model: str = "claude-sonnet-4-20250514"
    temperature: float = 0.3
    max_tokens: int = 8192
    timeout: timedelta = field(default_factory=lambda: timedelta(seconds=120))
    max_retries: int = 3
    context_window management: bool = True
    cache_enabled: bool = True


@dataclass
class AgentConfig:
    """Agent execution configuration"""
    parallel_execution: bool = True
    max_concurrent_agents: int = 4
    graceful_degradation: bool = True
    error_recovery_max_retries: int = 2
    output_validation: bool = True
    token_tracking: bool = True


@dataclass
class QualityGateConfig:
    """Quality gate enforcement configuration"""
    strict_mode: bool = False  # If True, block output on any gate failure
    auto_fix_enabled: bool = True
    max_fix_retries: int = 2
    universal_gates: List[str] = field(default_factory=lambda: ["U1", "U2", "U3", "U4", "U5", "U6"])
    domain_gates: List[str] = field(default_factory=lambda: ["G1", "G2", "G3", "G4"])


@dataclass
class Config:
    """Root configuration for esports-fairness-scoring"""

    # Paths
    project_root: Path = field(default_factory=lambda: Path(__file__).parent.parent)
    skills_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "skills")
    tools_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "tools")
    knowledge_file: Path = field(default_factory=lambda: Path(__file__).parent.parent / "SECOND-KNOWLEDGE-BRAIN.md")
    logs_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "logs")

    # Sub-configurations
    crawl: CrawlConfig = field(default_factory=CrawlConfig)
    llm: LLMConfig = field(default_factory=LLMConfig)
    agents: AgentConfig = field(default_factory=AgentConfig)
    quality_gates: QualityGateConfig = field(default_factory=QualityGateConfig)

    # Environment
    log_level: LogLevel = LogLevel.INFO
    environment: str = "production"  # development, staging, production

    # Feature flags
    enable_metrics: bool = True
    enable_tracing: bool = False
    enable_caching: bool = True

    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables with defaults"""
        env = os.environ

        config = cls()

        # Override from environment
        if "LOG_LEVEL" in env:
            config.log_level = LogLevel(env["LOG_LEVEL"])
        if "ENVIRONMENT" in env:
            config.environment = env["ENVIRONMENT"]
        if "ENABLE_METRICS" in env:
            config.enable_metrics = env["ENABLE_METRICS"].lower() == "true"

        # LLM overrides
        if "LLM_PROVIDER" in env:
            config.llm.provider = LLMProvider(env["LLM_PROVIDER"])
        if "LLM_MODEL" in env:
            config.llm.model = env["LLM_MODEL"]
        if "LLM_TEMPERATURE" in env:
            config.llm.temperature = float(env["LLM_TEMPERATURE"])
        if "LLM_MAX_TOKENS" in env:
            config.llm.max_tokens = int(env["LLM_MAX_TOKENS"])

        # Crawl overrides
        if "CRAWL_ENABLED" in env:
            config.crawl.enabled = env["CRAWL_ENABLED"].lower() == "true"

        return config

    def validate(self) -> bool:
        """Validate configuration consistency"""
        errors = []

        # Validate paths exist or can be created
        if not self.project_root.exists():
            errors.append(f"Project root does not exist: {self.project_root}")

        if not self.skills_dir.exists():
            errors.append(f"Skills directory does not exist: {self.skills_dir}")

        # Validate LLM settings
        if self.llm.temperature < 0 or self.llm.temperature > 2:
            errors.append(f"LLM temperature must be between 0 and 2, got {self.llm.temperature}")

        if self.llm.max_tokens < 1:
            errors.append(f"LLM max_tokens must be positive, got {self.llm.max_tokens}")

        # Validate agent settings
        if self.agents.max_concurrent_agents < 1:
            errors.append(f"Max concurrent agents must be at least 1, got {self.agents.max_concurrent_agents}")

        if errors:
            raise ValueError(f"Configuration validation failed:\n" + "\n".join(f"  - {e}" for e in errors))

        return True


# Global configuration instance
_config: Optional[Config] = None


def get_config() -> Config:
    """Get the global configuration instance (lazy loaded)"""
    global _config
    if _config is None:
        _config = Config.from_env()
        _config.validate()
    return _config


def set_config(config: Config) -> None:
    """Set the global configuration instance (for testing)"""
    global _config
    _config = config
    _config.validate()
