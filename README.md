# esports-fairness-scoring

**Fairness Scoring Analysis for Esports Tournaments**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

A professional-grade Claude Code harness for **Esports Tournament Fairness & Integrity Scoring** — gathers real-time
authoritative data, applies recognized domain methods, integrates academic
research, and delivers evidence-backed, risk-disclosed outputs.

## Features
- **Flexible Agent Architecture**: Modular skill registry with chain-of-thought routing
- **Production-Grade Hooks**: Lifecycle hooks for validation, metrics, error recovery, and auto-fix
- **Real-time Data Aggregation**: Authoritative Esports Tournament Fairness & Integrity Scoring sources
- **Systematic Domain Analysis**: Evidence-backed fairness scoring across multiple dimensions
- **Academic Research Integration**: Auto-updating knowledge base with tiered evidence hierarchy
- **Risk/Limitation-Disclosed Outputs**: Scenario coverage with transparent disclosure
- **Self-Improving Pipeline**: Weekly knowledge crawl with SHA256 deduplication
- **Type-Safe Configuration**: Environment-based configuration with validation
- **Graceful Degradation**: 5-level degradation system with explicit limitation flags
- **Quality Gate Enforcement**: Universal (U1-U6) and domain (G1-G4) gates with auto-fix

## Installation

### Requirements
- Python 3.11+
- Claude Code or Claude.ai with skill support

### Setup

```bash
# Clone or navigate to project directory
cd esports-fairness-scoring

# Run setup script
bash scripts/setup.sh

# Or manually install dependencies
pip install -r requirements.txt
```

### Configuration

The harness uses environment variables for configuration:

```bash
# Core settings
export LOG_LEVEL=INFO
export ENVIRONMENT=production

# LLM settings
export LLM_PROVIDER=anthropic
export LLM_MODEL=claude-sonnet-4-20250514
export LLM_TEMPERATURE=0.3
export LLM_MAX_TOKENS=8192

# Feature flags
export ENABLE_METRICS=true
export ENABLE_CACHING=true
```

See `config/settings.py` for all available configuration options.

### Skill Installation

Install skill files to your Claude skills directory:

```bash
# Copy to Claude skills directory
cp -r skills/* ~/.claude/skills/
cp SKILL.md ~/.claude/skills/esports-fairness-scoring.md
```

Or use directly from the project directory via CLAUDE.md.

## Usage

### Basic Usage

Invoke the skill with your query:

```
/esports-fairness-scoring Analyze the fairness of the VALORANT Champions Tour 2024
```

### Advanced Usage

**Targeted Assessment:**
```
/esports-fairness-scoring Assess the integrity risks for the upcoming Dota 2 International
```

**Comparative Analysis:**
```
/esports-fairness-scoring Compare fairness between ESL Pro League and FACEIT Major
```

**Risk Assessment:**
```
/esports-fairness-scoring Evaluate match-fixing risk for this regional tournament
```

**Consultation:**
```
/esports-fairness-scoring What are the best practices for anti-cheat in FPS tournaments?
```

### Programmatic Usage

```python
from scripts.agent_execution import create_execution_engine

# Create execution engine
engine = create_execution_engine()

# Execute full harness
result = engine.execute_harness(
    user_query="Analyze the fairness of VCT 2024",
    language="en"
)

# Access results
print(f"Status: {result['status']}")
print(f"Execution time: {result['execution_time_seconds']:.2f}s")
print(f"Quality gates passed: {result['final_output']['quality_gates']['passed']}")
```

### Vietnamese Language Support

The harness automatically detects Vietnamese input and outputs in Vietnamese:

```
/esports-fairness-scoring Phân tích tính công bằng của giải VCS 2024
```

Output language can also be specified explicitly.

## Architecture

### Flexible Agent System

The harness implements a production-grade multi-agent architecture:

- **Skill Registry**: Central registry for all skills with dependency resolution
- **Chain-of-Thought Router**: Intent classification and execution path selection
- **Lifecycle Hooks**: before_execution, after_execution, on_error, on_quality_gate_failure
- **Agent Execution Engine**: Parallel/sequential execution with context management
- **Quality Gate System**: 10 gates (6 universal + 4 domain) with auto-fix

### Directory Structure

```
esports-fairness-scoring/
├── config/              # Type-safe configuration management
│   ├── settings.py      # Configuration dataclasses
│   └── __init__.py
├── assets/              # Static resources and schemas
│   ├── schemas/         # JSON schemas for validation
│   │   ├── skill-registry-schema.json
│   │   ├── agent-message-schema.json
│   │   └── analysis-output-schema.json
│   └── system-architecture.md  # Complete architecture docs
├── references/          # Domain knowledge and templates
│   ├── domain-knowledge/
│   │   └── esports-integrity-basics.md
│   └── prompt-templates/
│       └── agent-instructions.md
├── scripts/            # Automation and hooks
│   ├── hooks/
│   │   └── lifecycle.py  # Hooks system implementation
│   ├── agent_execution.py  # Agent execution engine
│   ├── validate_skill_registry.py
│   └── setup.sh
├── skills/             # Skill definitions
│   ├── main.md
│   ├── sub-gather-requirements.md
│   ├── sub-evidence-collector.md
│   ├── sub-core-analysis.md
│   ├── sub-knowledge-updater.md
│   └── sub-advisor.md
├── tools/              # Knowledge crawl pipeline
│   ├── knowledge_updater.py
│   └── test_knowledge_updater.py
├── SKILL.md            # Skill registry documentation
├── SECOND-KNOWLEDGE-BRAIN.md  # Living knowledge base
└── requirements.txt    # Python dependencies
```

### Execution Flow

1. **Pre-Flight**: Language detection (vi/en)
2. **Step 1**: Gather requirements → structured scope
3. **Step 2**: Collect evidence → authoritative data bundle
4. **Step 3**: Core analysis → fairness scorecard
5. **Step 4**: Knowledge query → academic evidence
6. **Step 5**: Advisor synthesis → risk-disclosed conclusion
7. **Quality Gates**: Verify all 10 gates with auto-fix

See `assets/system-architecture.md` for detailed architecture documentation and `SKILL.md` for the complete skill registry.

## Quality Gates
Universal gates U1–U6 plus domain gates defined in `skills/main.md`.

## Data Sources
- Esports integrity references (ESIC)
- Tournament rulebooks (Liquipedia)
- Anti-cheat vendor docs
- Match-fixing detection references
- Sports-integrity research (Carpenter, Haberfeld)
- Esports Charts & match data

## Development

### Project Structure

See `assets/system-architecture.md` for the complete architecture documentation.

### Adding Custom Skills

1. Create skill file in `skills/` directory
2. Follow the skill template with required sections
3. Add to `SKILL.md` registry
4. Implement quality gates if applicable
5. Test with validation scripts

### Adding Custom Hooks

```python
from scripts.hooks.lifecycle import Hook, HookContext, HookResult, HookType

class MyCustomHook(Hook):
    def __init__(self):
        super().__init__(
            name="my_custom_hook",
            hook_type=HookType.BEFORE_EXECUTION,
            priority=HookPriority.NORMAL
        )

    def execute(self, context: HookContext) -> HookResult:
        # Your hook logic here
        return HookResult(
            success=True,
            message="Hook executed successfully",
            data={}
        )

# Register the hook
from scripts.hooks.lifecycle import get_hook_registry
registry = get_hook_registry()
registry.register(MyCustomHook())
```

### Testing

```bash
# Run all validators
make validate

# Or run individually
python tools/validate_project.py
python tools/test_knowledge_updater.py
python tools/run_test_scenarios.py
python scripts/validate_skill_registry.py
```

### Validation

All schemas are validated against JSON schemas in `assets/schemas/`:

- `skill-registry-schema.json` — Skill registry structure
- `agent-message-schema.json` — Inter-agent communication
- `analysis-output-schema.json` — Analysis output format

### Logging

Logs are written to `logs/` directory:
- `execution.log` — Harness execution logs
- `metrics/` — Per-execution metrics files
- `errors.log` — Error-specific logs

### Knowledge Base Update

```bash
# Manual crawl (dry-run)
python tools/knowledge_updater.py --dry-run

# Full crawl
python tools/knowledge_updater.py

# Custom keywords
python tools/knowledge_updater.py --keywords "esports gambling integrity"

# News only
python tools/knowledge_updater.py --news-only
```

## Knowledge Base
`SECOND-KNOWLEDGE-BRAIN.md` is auto-updated weekly via `tools/knowledge_updater.py`.

## Roadmap
- [x] Phase 0: Architecture
- [x] Phase 1: Core sub-skills
- [x] Phase 2: Main harness + gates
- [x] Phase 3: Knowledge pipeline
- [x] Phase 4: Testing
- [x] Phase 5: Integration & polish — PRODUCTION READY v1.0.0
- [x] Phase 5+: Architecture Enhancement — PRODUCTION READY v1.1.0

## License
MIT — see [LICENSE](LICENSE).

## Contributing
We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Code of Conduct
Please read and follow our [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Security
To report a security vulnerability, please see [SECURITY.md](SECURITY.md).

## Changelog
See [CHANGELOG.md](CHANGELOG.md) for version history and release notes.

## Citation
```bibtex
@software{esports-fairness-scoring,
  title = {esports-fairness-scoring: Fairness Scoring Analysis for Esports Tournaments},
  year = {2025},
  version = {1.1.0}
}
```


## Why This Skill

Esports Tournament Fairness & Integrity Scoring practitioners face fragmented data, inconsistent methodology, and tools
that do not self-improve. This skill unifies authoritative real-time data, recognized
domain methods, and a continuously-updated academic knowledge base into one
evidence-backed, risk-disclosed workflow.

## Roadmap

- [x] Phase 0: Architecture
- [x] Phase 1: Core sub-skills (5)
- [x] Phase 2: Main harness + gates
- [x] Phase 3: Knowledge pipeline
- [x] Phase 4: Testing
- [x] Phase 5: Integration & polish â€” PRODUCTION READY v1.0.0
