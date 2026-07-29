# CLAUDE.md — Skill 258: esports-fairness-scoring

## Skill Identity
- **Skill Name:** `esports-fairness-scoring`
- **Tagline:** Fairness Scoring Analysis for Esports Tournaments — Esports Tournament Fairness & Integrity Scoring analysis & decision-support harness.
- **Current Phase:** Phase 0 — Architecture & Research
- **Folder:** `D:\972026\258-esports-fairness-scoring\`

---

## Problem This Skill Solves

This skill provides a structured, evidence-backed analytical workflow for
**Esports Tournament Fairness & Integrity Scoring**. It gathers authoritative real-time and reference data, applies
recognized domain methods, cross-references academic research, and delivers
actionable outputs that are fully evidenced, risk/limitation-disclosed, and
traceable to authoritative sources — continuously self-improving through an
automated knowledge crawl pipeline.

---

## Harness Flow Summary

```
/esports-fairness-scoring invoked
│
├─ Step 1: sub-gather-requirements   → Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching.
├─ Step 2: sub-evidence-collector   → Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources.
├─ Step 3: sub-core-analysis   → Analyze and score the fairness of an esports tournament across format, integrity, rules, and incentives, grounded in sports-integrity research.
├─ Step 4: sub-knowledge-updater   → Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline.
├─ Step 5: sub-advisor   → Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions.
└─ Step 6: main (quality gate)       → verify evidence hierarchy, disclosure, output polish
```

---

## Sub-Skills

| `skills/sub-gather-requirements.md` | Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching. |
| `skills/sub-evidence-collector.md` | Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources. |
| `skills/sub-core-analysis.md` | Analyze and score the fairness of an esports tournament across format, integrity, rules, and incentives, grounded in sports-integrity research. |
| `skills/sub-knowledge-updater.md` | Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline. |
| `skills/sub-advisor.md` | Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions. |

---

## Tools Required

- **WebSearch** — live domain news, reports, standards updates
- **WebFetch** — scrape Esports Tournament Fairness & Integrity Scoring authoritative sources
- **Read / Write** — read SECOND-KNOWLEDGE-BRAIN.md; append knowledge entries
- **Bash** — run `tools/knowledge_updater.py` for periodic crawl
- **Skill** — invoke sub-skills sequentially through the harness
- **Python Scripts** — execute hooks, validation, and automation scripts in scripts/

## Specialized System Elements

### Flexible Agent Architecture
- **Skill Registry** (`SKILL.md`): Central registry with dependency resolution
- **Hooks System** (`scripts/hooks/lifecycle.py`): Lifecycle hooks for validation, metrics, error recovery
- **Agent Execution Engine** (`scripts/agent_execution.py`): Multi-agent orchestration with context management
- **Chain-of-Thought Router** (`references/prompt-templates/`): Intent classification and execution path selection

### Configuration Management
- **Type-Safe Config** (`config/settings.py`): Dataclass-based configuration with environment variable support
- **Schema Validation** (`assets/schemas/`): JSON schemas for all inputs and outputs
- **Feature Flags**: Environment-based feature toggles for metrics, tracing, caching

### Knowledge Base
- **Domain Reference** (`references/domain-knowledge/`): Static domain knowledge for grounding
- **Prompt Templates** (`references/prompt-templates/`): Reusable agent instruction templates
- **Living Knowledge** (`SECOND-KNOWLEDGE-BRAIN.md`): Auto-updated via crawl pipeline

---

## Knowledge Sources

### Domain Authoritative Sources
- Esports integrity references (ESIC)
- Tournament rulebooks (Liquipedia)
- Anti-cheat vendor docs
- Match-fixing detection references
- Sports-integrity research (Carpenter, Haberfeld)
- Esports Charts & match data

### Academic & Research Sources
- Sport Management Review — Elsevier
- Journal of Sport and Social Issues — SAGE
- Computers in Human Behavior — Elsevier
- IEEE Transactions on Games
- Entertainment Computing — Elsevier
- Journal of Gambling Issues

### Academic Crawl Targets
- Semantic Scholar / Google Scholar for "Esports Tournament Fairness & Integrity Scoring" keyword clusters
- Domain preprint servers where applicable
- Standards bodies and professional associations (see data sources)

---

## Supporting Python Tools

| File | Purpose |
|------|---------|
| `tools/knowledge_updater.py` | Crawl pipeline: fetches latest papers + news → appends to SECOND-KNOWLEDGE-BRAIN.md |

---

## Automated Knowledge Update Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python D:/972026/258-esports-fairness-scoring/tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python D:/972026/258-esports-fairness-scoring/tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

Manual: `python tools/knowledge_updater.py --dry-run` | `--keywords "..."` | `--news-only`

---

## Active Development Tasks

- [x] Phase 0: Architecture & source map (this file, PROJECT-detail.md, PDPT.md)
- [x] Phase 1: Core sub-skills (production-grade)
- [x] Phase 2: Main harness + quality gates + degradation
- [x] Phase 3: Knowledge pipeline + tests + cron
- [x] Phase 4: Testing & validation (all validators pass)
- [x] Phase 5: Integration & polish (PRODUCTION READY v1.0.0)
- [x] **Phase 5+: Architecture Enhancement** — Flexible agent architecture with hooks system, modular directories, and production-grade configuration management

### Architecture Enhancement (2025-01-28)

**Completed:**
- [x] Flexible agent & skill architecture with dependency resolution
- [x] Lifecycle hooks system (before/after/on_error/on_gate_failure)
- [x] Type-safe configuration management with environment variable support
- [x] Modular directory structure (/config, /assets, /references, /scripts)
- [x] Agent execution engine with context management and token tracking
- [x] Skill registry with comprehensive documentation
- [x] JSON schema validation for all inputs and outputs
- [x] Complete system architecture documentation

---

## References

- `PROJECT-detail.md` — full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — build roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
- `D:\972026\SKILL-STANDARD.md` — library-wide standard
- Reference impl: `D:\vn-finance-analysis-hd-skill`
