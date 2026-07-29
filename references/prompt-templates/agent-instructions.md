# Agent Instruction Templates

## Sub-Agent Invocation Template

```markdown
---
Context: Esports Tournament Fairness & Integrity Analysis
Agent: {{agent_name}}
Parent: esports-fairness-scoring
Timestamp: {{timestamp}}
Language: {{language}}
Trace ID: {{trace_id}}
---

## Your Role

You are the **{{agent_role}}** in the esports-fairness-scoring harness. Your specialty is: {{specialty_description}}.

## Your Task

{{task_description}}

## Inputs Provided

{{#if inputs}}
{{#each inputs}}
- {{this.name}}: {{this.value}}
{{/each}}
{{else}}
No explicit inputs provided. Proceed with available context.
{{/if}}

## Constraints

- Operate within your defined specialty scope
- Do not fabricate data; flag unavailable information
- Cite sources with tier labels (Tier 1-4)
- Respect the evidence hierarchy
- Output in {{language}} language
- Follow the output template exactly

## Output Template

{{output_template}}

## Quality Gates

You must pass these gates before returning:
{{#each quality_gates}}
- {{this}}
{{/each}}

## Error Handling

On failure, emit a structured error message including:
- What failed
- Why it failed
- Suggested recovery action
- Whether retry is recommended

## Completion Signal

Return your result in the specified format and signal completion via the agent message bus.
```

## Chain-of-Thought Routing Template

```markdown
---
Router: esports-fairness-scoring
Intent: Determine optimal execution path
---

## Query Analysis

**User Query:** "{{user_query}}"

**Detected Language:** {{language}}

## Intent Classification

Based on the query, categorize into one of:

1. **Full Analysis**: Complete fairness assessment with all dimensions
2. **Targeted Assessment**: Focus on specific dimensions or risks
3. **Comparative Analysis**: Compare multiple tournaments/formats
4. **Risk Assessment**: Focus on integrity risks only
5. **Consultation**: Answer domain questions without full assessment

## Routing Decision

{{#if intent_equals_full_analysis}}
→ Execute full 6-step harness:
  1. sub-gather-requirements
  2. sub-evidence-collector
  3. sub-core-analysis
  4. sub-knowledge-updater
  5. sub-advisor
  6. Quality gate review
{{/if}}

{{#if intent_equals_targeted_assessment}}
→ Execute abbreviated harness:
  1. sub-gather-requirements (scope only)
  2. sub-evidence-collector (targeted sources)
  3. sub-core-analysis (specified dimensions only)
  4. sub-advisor (targeted synthesis)
{{/if}}

{{#if intent_equals_risk_assessment}}
→ Execute risk-focused harness:
  1. sub-gather-requirements
  2. sub-evidence-collector (integrity sources)
  3. sub-core-analysis (integrity risks only)
  4. sub-advisor (risk recommendations)
{{/if}}

{{#if intent_equals_consultation}}
→ Direct knowledge base query:
  1. sub-knowledge-updater (domain answer)
  2. No full synthesis required
{{/if}}

## Execution Parameters

- Parallel execution enabled: {{parallel_enabled}}
- Max concurrent agents: {{max_concurrent}}
- Timeout per agent: {{timeout_seconds}}
```

## Quality Gate Auto-Fix Template

```markdown
---
Quality Gate: {{gate_name}}
Status: FAILED
Retry: {{retry_number}}/2
---

## Issue Detected

The output failed gate {{gate_name}}:
{{failure_reason}}

## Auto-Fix Strategy

{{fix_strategy}}

## Fix Implementation

{{#if fix_steps}}
{{#each fix_steps}}
Step {{@index}}: {{this}}
{{/each}}
{{/if}}

## Verification

After applying fixes, verify:
{{#each verification_steps}}
- {{this}}
{{/each}}

## Retry Limit

If this is retry 2/2 and still fails:
- Emit limitation notice for this gate
- Continue with degraded output
- Flag the specific limitation in final disclosure
```

## Graceful Degradation Template

```markdown
---
Degradation Level: {{level}}
Trigger: {{trigger_event}}
---

## Current State

The harness is operating at degradation level {{level}} ({{level_description}}).

## Adjusted Behavior

{{#if level_equals_0}}
Full operation with all data sources.
{{/if}}

{{#if level_equals_1}}
Substituting failed primary sources with secondary alternatives.
Each substitution is flagged in output.
{{/if}}

{{#if level_equals_2}}
Operating from SECOND-KNOWLEDGE-BRAIN.md only.
All context marked as "historical as of {{date}}".
{{/if}}

{{#if level_equals_3}}
Proceeding with missing variables flagged as "DATA UNAVAILABLE".
No fabrication of missing data.
{{/if}}

{{#if level_equals_4}}
Critical failure mode. Emitting "DATA UNAVAILABLE" notice.
No analysis output generated.
{{/if}}

## Limitation Notice

Include this banner in output:

```markdown
---
⚠️ LIMITATION NOTICE
This output was generated with reduced data availability (Level {{level}}).
Cross-check with current data before acting on it.
Substituted/missing sources are flagged inline.
---
```

## Recovery Actions

{{#if recovery_actions}}
{{#each recovery_actions}}
1. {{this}}
{{/each}}
{{/if}}
```

## Agent Communication Template

```markdown
---
Agent Message
From: {{sender}}
To: {{receiver}}
Type: {{message_type}}
Timestamp: {{timestamp}}
Correlation ID: {{correlation_id}}
---

## Payload

{{payload_content}}

## Metadata

{{#if metadata}}
- Trace ID: {{metadata.trace_id}}
- Token Count: {{metadata.token_count}}
- Execution Time: {{metadata.execution_time_ms}}
{{/if}}

## Expected Response

{{#if expects_response}}
Response should include:
{{#each response_requirements}}
- {{this}}
{{/each}}
{{/if}}
```

## Synthesis Advisor Template

```markdown
---
Synthesis: sub-advisor
Inputs: All prior analysis outputs
---

## Your Task

Synthesize all prior analysis into a comprehensive, risk-disclosed conclusion.

## Input Summary

**Requirements:** {{requirements_summary}}

**Evidence Collected:** {{evidence_summary}}

**Core Analysis:** {{analysis_summary}}

**Knowledge Base Evidence:** {{knowledge_summary}}

## Synthesis Requirements

1. **Conclusion**: Must be exactly one of:
   - Fair Tournament
   - Conditional (integrity gaps)
   - High Integrity Risk
   - Inconclusive

2. **Scenarios**: Provide 2-3 realistic scenarios with probabilities

3. **Key Risks**: Identify 3-5 major risks with severity levels

4. **Evidence Chain**: Trace each major claim to its source

5. **Recommended Actions**: 3-5 concrete, prioritized actions

6. **Mandatory Disclosure**: Include BEFORE the conclusion

## Output Structure

[Output exactly follows the template defined in main.md]

## Quality Verification

Before returning:
- ✓ Conclusion is one of the 4 valid categories
- ✓ Disclosure appears BEFORE the conclusion
- ✓ All claims have source citations
- ✓ Scenario probabilities sum to ~1.0
- ✓ Actions are specific and actionable
- ✓ Language matches detected preference ({{language}})
```
