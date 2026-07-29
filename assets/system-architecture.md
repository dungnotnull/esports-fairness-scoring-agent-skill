# System Architecture: esports-fairness-scoring

## Overview

The esports-fairness-scoring harness implements a **flexible, production-grade multi-agent architecture** with modular skill registration, lifecycle hooks, and graceful degradation.

## Core Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         USER INVOCATION LAYER                               │
│  /esports-fairness-scoring [query]  →  Language Detection (vi/en)          │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SKILL REGISTRY LAYER                                  │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  Chain-of-Thought Router                                              │   │
│  │  • Analyze query intent                                                │   │
│  │  • Match against routing rules                                         │   │
│  │  • Select execution path                                               │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                      │                                        │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  Skill Registry                                                       │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐      │   │
│  │  │ sub-gather  │ │ sub-evid    │ │ sub-core    │ │ sub-advisor │      │   │
│  │  │ -requirements │ -collector │ │ -analysis   │ │             │      │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘      │   │
│  │  ┌─────────────────────────────────┐ ┌─────────────────────────────┐    │   │
│  │  │ sub-knowledge-updater            │ │ main (quality gate)         │    │   │
│  │  └─────────────────────────────────┘ └─────────────────────────────┘    │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         EXECUTION LAYER                                       │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  LIFECYCLE HOOKS SYSTEM                                              │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐      │   │
│  │  │ before_exec │ │ after_exec  │ │ on_error    │ │ on_gate_fail│      │   │
│  │  │ - validate  │ │ - log       │ │ - recover   │ │ - auto-fix  │      │   │
│  │  │ - authorize │ │ - metrics   │ │ - fallback  │ │ - retry     │      │   │
│  │  │ - init      │ │ - cleanup   │ │ - notify    │ │ - degrade   │      │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘      │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                      │                                        │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  AGENT EXECUTION ENGINE                                               │   │
│  │  • Parallel execution manager (configurable max concurrency)            │   │
│  │  • Context window management                                           │   │
│  │  • Token consumption tracking                                         │   │
│  │  • Error recovery with graceful degradation                           │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         TOOL LAYER                                            │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐            │
│  │ WebSearch   │ │ WebFetch    │ │ Read/Write  │ │ Bash        │            │
│  │ • Live data │ │ • Docs      │ │ • Files     │ │ • Scripts   │            │
│  │ • News      │ │ • Standards │ │ • Knowledge │ │ • Crawl     │            │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘            │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DATA LAYER                                            │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  KNOWLEDGE BASE                                                       │   │
│  │  • SECOND-KNOWLEDGE-BRAIN.md (living, crawl-updated)                   │   │
│  │  • Tiered evidence hierarchy (1-4)                                     │   │
│  │  • SHA256 deduplication                                               │   │
│  │  • Composite scoring (recency + relevance + citations)                │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │  CONFIGURATION                                                        │   │
│  │  • Type-safe environment variables                                    │   │
│  │  • Feature flags                                                      │   │
│  │  • LLM provider settings                                              │   │
│  │  • Quality gate enforcement modes                                     │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Graceful Degradation Levels

```
Level 0: Full Operation
├─ All primary sources reachable
├─ Real-time data available
└─ Complete evidenced analysis

Level 1: Partial Degradation
├─ Some primary sources fail
├─ Secondary/aggregate sources substituted
└─ Each substitution flagged

Level 2: Knowledge Base Mode
├─ Most live sources fail
├─ SECOND-KNOWLEDGE-BRAIN.md only
└─ "Historical context as of [date]" banner

Level 3: Missing Input Variables
├─ Required variables missing/stale
├─ Proceed with available data
└─ Missing data marked "DATA UNAVAILABLE"

Level 4: Critical Failure
├─ All sources AND knowledge base fail
├─ Emit "DATA UNAVAILABLE" notice
└─ Do NOT fabricate output
```

## Quality Gate Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    QUALITY GATE SYSTEM                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  UNIVERSAL GATES (U1-U6)                                    │
│  ├─ U1: ≥3 sources, ≥1 academic/authoritative             │
│  ├─ U2: Disclosure before recommendation                    │
│  ├─ U3: Evidence hierarchy (Tier 1-4) per source            │
│  ├─ U4: Language matches user preference                    │
│  ├─ U5: Output template validation                         │
│  └─ U6: Every claim traced or flagged                      │
│                                                             │
│  DOMAIN GATES (G1-G4)                                      │
│  ├─ G1: Fairness dimensions scored                         │
│  ├─ G2: Integrity risks assessed with signals              │
│  ├─ G3: Dispute/incentive alignment addressed               │
│  └─ G4: Inclusion/accessibility scored                      │
│                                                             │
│  ENFORCEMENT FLOW:                                         │
│  1. Apply gate in order                                    │
│  2. On failure → execute auto-fix                          │
│  3. Retry (max 2 attempts)                                 │
│  4. If still failed → emit limitation + continue           │
│  5. Final output includes gate status + limitations        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Inter-Agent Communication

All agents communicate via structured messages following the agent-message-schema.json:

- **Request**: Skill invocation with parameters
- **Response**: Result with data and metadata
- **Event**: Lifecycle events (started, completed, failed)
- **Error**: Structured error with recovery suggestions
- **Control**: Flow control (pause, resume, terminate)

## Token Management Strategy

1. **Context Window Monitoring**: Track usage percentage per agent
2. **Progressive Compression**: Summarize intermediate results when approaching limit
3. **Selective Loading**: Load reference materials on-demand only
4. **Caching**: Cache LLM responses for deterministic operations
5. **Budgeting**: Allocate token budgets per sub-skill

## Error Recovery Matrix

| Error Type | Detection | Recovery | Retry Limit |
|------------|-----------|----------|-------------|
| Source timeout | no response 30s | retry alternate source | 3 |
| Invalid input | schema mismatch | ask user to confirm | 2 |
| Missing input | field absent | proceed + flag | n/a |
| Stale reading | timestamp old | flag + request refresh | 1 |
| Knowledge miss | no matches | WebSearch gap-fill | 2 |
| Conflicting actions | mutually exclusive | apply precedence | n/a |
| Envelope unavailable | no setpoint | genus fallback + flag | 1 |
| Object ambiguous | classification unclear | ask user to confirm | 2 |

## Extension Points

1. **Custom Skills**: Add new skills to the registry following the skill schema
2. **Custom Hooks**: Register lifecycle hooks in config/hooks.json
3. **Custom Tools**: Define tool schemas in assets/schemas/
4. **Custom Routing**: Add routing rules in config/routing-rules.json
5. **Custom Quality Gates**: Extend domain gates in main.md

## Production Considerations

- **Logging**: Structured JSON logs with trace IDs
- **Metrics**: Token usage, execution time, degradation events
- **Tracing**: Distributed tracing for multi-agent flows
- **Caching**: LLM response caching with TTL
- **Rate Limiting**: Per-provider rate limit awareness
- **Secrets Management**: Environment-based configuration
