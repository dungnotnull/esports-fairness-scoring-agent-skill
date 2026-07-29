#!/usr/bin/env python3
"""
Skill Registry Validator for esports-fairness-scoring
Validates skill registry configuration against schema
"""

import sys
import json
from pathlib import Path
from typing import Dict, List, Any
import re


def load_schema(schema_path: Path) -> Dict[str, Any]:
    """Load JSON schema"""
    try:
        with open(schema_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"ERROR: Failed to load schema {schema_path}: {e}")
        sys.exit(1)


def validate_skill_file(skill_file: Path) -> Dict[str, Any]:
    """Validate a single skill file"""
    errors = []
    warnings = []
    skill_info = {}

    try:
        content = skill_file.read_text(encoding='utf-8')

        # Check for YAML frontmatter
        frontmatter_match = re.match(r'^---$(.*?)^---$', content, re.MULTILINE | re.DOTALL)
        if not frontmatter_match:
            errors.append("Missing YAML frontmatter")
            return {"valid": False, "errors": errors, "warnings": warnings}

        # Parse frontmatter
        frontmatter_text = frontmatter_match.group(1)
        frontmatter = {}
        for line in frontmatter_text.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                frontmatter[key.strip()] = value.strip()

        skill_info['frontmatter'] = frontmatter

        # Validate required frontmatter fields
        required_fields = ['name', 'description']
        for field in required_fields:
            if field not in frontmatter:
                errors.append(f"Missing required frontmatter field: {field}")

        # Validate content sections
        # Main harness (main.md) has different structure than sub-skills
        if skill_file.name == 'main.md':
            required_sections = ['## Role', '## Harness Execution Protocol', '## Tools']
        else:
            required_sections = ['## Role', '## Workflow', '## Tools', '## Output Format']

        for section in required_sections:
            if section not in content:
                errors.append(f"Missing required section: {section}")

        # Check for Quality Gates section (optional but recommended)
        if '## Quality Gates' not in content:
            warnings.append("Missing recommended section: Quality Gates")

        skill_info['valid'] = len(errors) == 0
        skill_info['errors'] = errors
        skill_info['warnings'] = warnings

    except Exception as e:
        errors.append(f"Failed to read/parse skill file: {e}")
        skill_info['valid'] = False
        skill_info['errors'] = errors
        skill_info['warnings'] = warnings

    return skill_info


def validate_registry(project_root: Path) -> bool:
    """Validate the skill registry"""
    print("=== Skill Registry Validation ===\n")

    all_valid = True

    # Load schemas
    schema_dir = project_root / 'assets' / 'schemas'
    registry_schema = load_schema(schema_dir / 'skill-registry-schema.json')
    output_schema = load_schema(schema_dir / 'analysis-output-schema.json')

    print(f"[OK] Loaded {len(registry_schema)} schema definitions")
    print(f"[OK] Loaded output schema\n")

    # Validate SKILL.md
    skill_md = project_root / 'SKILL.md'
    if not skill_md.exists():
        print("ERROR: SKILL.md not found!")
        return False

    print("Validating SKILL.md...")
    skill_md_content = skill_md.read_text(encoding='utf-8')

    # Check SKILL.md has required sections
    required_sections = [
        '## Skill Registration',
        '## Skill Resolution',
        '## Skill Execution',
        '## Tool Definitions',
        '## Input/Output Schemas',
        '## Quality Gates'
    ]

    for section in required_sections:
        if section not in skill_md_content:
            print(f"  [FAIL] Missing section: {section}")
            all_valid = False
        else:
            print(f"  [OK] Found section: {section}")

    print()

    # Validate individual skill files
    skills_dir = project_root / 'skills'
    if not skills_dir.exists():
        print("ERROR: skills/ directory not found!")
        return False

    print("Validating skill files...")
    skill_files = list(skills_dir.glob('*.md'))
    if not skill_files:
        print("  [FAIL] No skill files found")
        return False

    print(f"  Found {len(skill_files)} skill files\n")

    for skill_file in sorted(skill_files):
        print(f"  Validating: {skill_file.name}")
        result = validate_skill_file(skill_file)

        if result['valid']:
            print(f"    [OK] Valid")
        else:
            print(f"    [FAIL] Invalid")
            all_valid = False

        for error in result.get('errors', []):
            print(f"      ERROR: {error}")

        for warning in result.get('warnings', []):
            print(f"      WARNING: {warning}")

        print()

    # Validate schemas
    print("Validating schema files...")
    schema_files = [
        'skill-registry-schema.json',
        'agent-message-schema.json',
        'analysis-output-schema.json'
    ]

    for schema_file in schema_files:
        schema_path = schema_dir / schema_file
        if schema_path.exists():
            try:
                schema = load_schema(schema_path)
                print(f"  [OK] {schema_file}: Valid JSON")
            except Exception as e:
                print(f"  [FAIL] {schema_file}: {e}")
                all_valid = False
        else:
            print(f"  [FAIL] {schema_file}: Not found")
            all_valid = False

    print()

    # Check required directories
    print("Checking required directories...")
    required_dirs = ['skills', 'tools', 'config', 'assets', 'references', 'scripts']

    for dir_name in required_dirs:
        dir_path = project_root / dir_name
        if dir_path.exists() and dir_path.is_dir():
            print(f"  [OK] {dir_name}/ exists")
        else:
            print(f"  [FAIL] {dir_name}/ missing")
            all_valid = False

    print()

    # Final result
    if all_valid:
        print("=== VALIDATION PASSED ===")
        return True
    else:
        print("=== VALIDATION FAILED ===")
        return False


def main():
    """Main entry point"""
    project_root = Path(__file__).parent.parent

    if not validate_registry(project_root):
        sys.exit(1)


if __name__ == '__main__':
    main()
