"""
validate_project.py — 972026 Skill Library
Verifies the 8-File Contract compliance for a skill project.
Exit code 0 = passes, non-zero = failures.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

checks_passed = 0
checks_failed = 0
failures = []

def ok(label, detail=""):
    global checks_passed
    checks_passed += 1

def fail(label, detail=""):
    global checks_failed
    checks_failed += 1
    failures.append(f"{label}: {detail}")

def require(cond, label, detail=""):
    (ok if cond else fail)(label, detail)

def read(p):
    return Path(p).read_text(encoding="utf-8") if Path(p).exists() else ""

# ---- 8-File Contract validation ----

# 1. CLAUDE.md
claude_md = read(ROOT / "CLAUDE.md")
require(bool(claude_md), "CLAUDE.md exists")
require("Skill Name:" in claude_md, "CLAUDE.md: Skill Identity")
require("Harness Flow Summary" in claude_md or "Harness Execution Protocol" in claude_md, "CLAUDE.md: harness flow")
require("## Sub-Skills" in claude_md, "CLAUDE.md: sub-skills section")
require("## Tools Required" in claude_md or "## Tools" in claude_md, "CLAUDE.md: tools section")
require("## Knowledge Sources" in claude_md or "## Data Sources" in claude_md, "CLAUDE.md: sources section")
require("## Active Development Tasks" in claude_md, "CLAUDE.md: active tasks section")

# 2. PROJECT-detail.md
pd = read(ROOT / "PROJECT-detail.md")
require(bool(pd), "PROJECT-detail.md exists")
require("## Problem Statement" in pd, "PROJECT-detail.md: problem statement")
require("## Target Users" in pd, "PROJECT-detail.md: target users")
require("## Harness Architecture" in pd, "PROJECT-detail.md: harness architecture")
require("## Full Sub-Skill Catalog" in pd or "## Full Sub-Skills" in pd, "PROJECT-detail.md: sub-skill catalog")
require("## E2E Execution Flow" in pd, "PROJECT-detail.md: E2E flow")
require("## SECOND-KNOWLEDGE-BRAIN Integration" in pd, "PROJECT-detail.md: knowledge integration")
require("## Idea (Vietnamese)" in pd, "PROJECT-detail.md: Vietnamese idea")

# 3. PROJECT-DEVELOPMENT-PHASE-TRACKING.md
pdpt = read(ROOT / "PROJECT-DEVELOPMENT-PHASE-TRACKING.md")
require(bool(pdpt), "PROJECT-DEVELOPMENT-PHASE-TRACKING.md exists")
require("## Phase 0:" in pdpt or "Phase 0" in pdpt, "PDPT: Phase 0 defined")
require("## Phase 1:" in pdpt or "Phase 1" in pdpt, "PDPT: Phase 1 defined")
require("## Phase 2:" in pdpt or "Phase 2" in pdpt, "PDPT: Phase 2 defined")
require("## Phase 3:" in pdpt or "Phase 3" in pdpt, "PDPT: Phase 3 defined")
require("## Phase 4:" in pdpt or "Phase 4" in pdpt, "PDPT: Phase 4 defined")
require("## Phase 5:" in pdpt or "Phase 5" in pdpt, "PDPT: Phase 5 defined")
require("## Progress Snapshot" in pdpt, "PDPT: progress snapshot")

# 4. README.md
readme = read(ROOT / "README.md")
require(bool(readme), "README.md exists")
require("## Features" in readme or "# " in readme, "README.md: content")
require("## Installation" in readme or "install" in readme.lower(), "README.md: installation")
require("## Usage" in readme, "README.md: usage")
require("## Architecture" in readme or "## Roadmap" in readme, "README.md: architecture or roadmap")
require("## License" in readme or "MIT" in readme, "README.md: license")

# 5. skills/main.md
main_md = read(ROOT / "skills" / "main.md")
require(bool(main_md), "skills/main.md exists")
require("---" in main_md, "main.md: YAML frontmatter")
require("name:" in main_md, "main.md: name in frontmatter")
require("description:" in main_md, "main.md: description in frontmatter")
require("## Role & Persona" in main_md, "main.md: role section")
require("## Quality Gates" in main_md, "main.md: quality gates section")
require("## Tools" in main_md, "main.md: tools section")
require("## Output Format" in main_md, "main.md: output format section")
require("## Graceful Degradation" in main_md or "## Error Handling" in main_md, "main.md: error handling")

# 6. Sub-skills (at least 4 sub-*.md files)
subs = list(SKILLS.glob("sub-*.md"))
require(len(subs) >= 4, f"sub-skills count >= 4", f"found {len(subs)}")

FM_RE = re.compile(r"^---\s*\n(.*?\n)---", re.S)
for sub in subs:
    txt = read(sub)
    m = FM_RE.search(txt)
    require(bool(m), f"{sub.name}: frontmatter exists")
    if m:
        require("name:" in m.group(1), f"{sub.name}: name in frontmatter")
        require("description:" in m.group(1), f"{sub.name}: description in frontmatter")
    require("## Role & Persona" in txt, f"{sub.name}: role section")
    require("## Workflow" in txt, f"{sub.name}: workflow section")
    require("## Output Format" in txt, f"{sub.name}: output format section")
    require("## Quality Gates" in txt, f"{sub.name}: quality gates section")

# 7. SECOND-KNOWLEDGE-BRAIN.md
brain = read(ROOT / "SECOND-KNOWLEDGE-BRAIN.md")
require(bool(brain), "SECOND-KNOWLEDGE-BRAIN.md exists")
require("## 1. Core" in brain or "## 1." in brain, "brain: section 1")
require("## 2. Key Research" in brain or "## 2." in brain, "brain: section 2")
require("## 3. State-of-the-Art" in brain or "## 3." in brain, "brain: section 3")
require("## 4. Authoritative Data Sources" in brain or "## 4." in brain, "brain: section 4")
require("## 6. Self-Update Protocol" in brain or "## 6." in brain, "brain: section 6")
require("## 7. Knowledge Update Log" in brain or "## 7." in brain, "brain: section 7")

# 8. tools/knowledge_updater.py
ku = read(ROOT / "tools" / "knowledge_updater.py")
require(bool(ku), "tools/knowledge_updater.py exists")
require("KNOWLEDGE_CONFIG" in ku, "knowledge_updater.py: KNOWLEDGE_CONFIG")
require("def fetch_", "knowledge_updater.py: fetch functions")
require("def score_entry" in ku, "knowledge_updater.py: scoring")
require("sha256" in ku, "knowledge_updater.py: dedup (sha256)")
require("append_to_brain" in ku, "knowledge_updater.py: append function")

# ---- Additional validation ----

# Check test files exist
tests = read(ROOT / "tests" / "test-scenarios.md")
require(bool(tests), "tests/test-scenarios.md exists")
require("Scenario" in tests, "test-scenarios.md: scenarios defined")

# ---- Report ----
total = checks_passed + checks_failed
print(f"[validate_project] {checks_passed}/{total} checks passed")
if failures:
    for f in failures:
        print(f"  - FAIL {f}")
    sys.exit(1)
print("[OK] 8-File Contract validated successfully")
sys.exit(0)
