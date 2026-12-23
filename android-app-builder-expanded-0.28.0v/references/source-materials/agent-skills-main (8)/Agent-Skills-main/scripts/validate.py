#!/usr/bin/env python3
"""Validate all SKILL.md files in the repository.

Ensures every skill follows the Agent Skills specification:
- Valid YAML frontmatter
- Required fields: name, description
- name matches folder name exactly
- name is lowercase with hyphens only, no consecutive/leading/trailing hyphens
- description is present and non-empty (1-1024 chars)
- Counts total skills and reports summary
"""

import os
import sys
import re
import yaml
from pathlib import Path

def parse_frontmatter(content: str) -> dict:
    """Parse YAML frontmatter from SKILL.md content."""
    if not content.startswith('---'):
        return {}
    
    # Find the closing ---
    parts = content.split('---', 2)
    if len(parts) < 3:
        return {}
    
    frontmatter_text = parts[1].strip()
    try:
        return yaml.safe_load(frontmatter_text) or {}
    except yaml.YAMLError as e:
        print(f"YAML parse error: {e}")
        return {}

def validate_name(name: str, folder_name: str) -> list[str]:
    """Validate skill name against rules."""
    errors = []
    if not name:
        errors.append("name is missing")
        return errors
    
    if name != folder_name:
        errors.append(f"name '{name}' does not match folder name '{folder_name}'")
    
    # Lowercase hyphens only
    if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', name):
        errors.append(f"name '{name}' must be lowercase letters, numbers, and single hyphens only (no leading/trailing/consecutive hyphens)")
    
    return errors

def validate_description(desc: str) -> list[str]:
    """Validate description field."""
    errors = []
    if not desc:
        errors.append("description is missing or empty")
        return errors
    
    if not isinstance(desc, str):
        errors.append("description must be a string")
        return errors
    
    length = len(desc.strip())
    if length < 1 or length > 1024:
        errors.append(f"description length {length} must be 1-1024 characters")
    
    return errors

def validate_skill(skill_path: Path) -> list[str]:
    """Validate a single SKILL.md file."""
    errors = []
    folder_name = skill_path.parent.name
    content = skill_path.read_text(encoding='utf-8')
    
    frontmatter = parse_frontmatter(content)
    
    if not frontmatter:
        errors.append("Missing or invalid YAML frontmatter (must start with --- and have closing ---)")
        return errors
    
    # Check required fields
    name = frontmatter.get('name', '')
    desc = frontmatter.get('description', '')
    
    name_errors = validate_name(name, folder_name)
    errors.extend(name_errors)
    
    desc_errors = validate_description(desc)
    errors.extend(desc_errors)
    
    # Optional but recommended checks
    if 'license' not in frontmatter:
        # Not error, but we can note
        pass
    
    # Check body has required sections (at least some content after frontmatter)
    body = content.split('---', 2)[-1].strip() if '---' in content else content
    required_sections = ['## Overview', '## When to Use This Skill', '## Prerequisites', '## Steps', '## Examples', '## Edge Cases & Error Handling', '## Verification']
    for section in required_sections:
        if section not in body:
            errors.append(f"Missing required section: {section}")
    
    # Check length (no stubs)
    line_count = len(content.splitlines())
    if line_count < 50:
        errors.append(f"SKILL.md is too short ({line_count} lines) - likely a stub. Minimum 50 lines required.")
    
    return errors

def main():
    repo_root = Path(__file__).parent.parent
    skills_dir = repo_root / 'skills'
    
    if not skills_dir.exists():
        print("❌ Error: skills/ directory not found")
        sys.exit(1)
    
    skill_files = list(skills_dir.glob('**/**/SKILL.md'))
    total_skills = len(skill_files)
    
    print(f"Found {total_skills} SKILL.md files to validate...")
    
    all_errors = {}
    valid_count = 0
    
    for skill_file in sorted(skill_files):
        rel_path = skill_file.relative_to(repo_root)
        errors = validate_skill(skill_file)
        
        if errors:
            all_errors[str(rel_path)] = errors
        else:
            valid_count += 1
    
    print("\n" + "=" * 60)
    if all_errors:
        print("❌ VALIDATION FAILED")
        print("=" * 60)
        for path, errs in all_errors.items():
            print(f"\n{path}:")
            for err in errs:
                print(f"  - {err}")
        print(f"\n{valid_count}/{total_skills} skills valid")
        sys.exit(1)
    else:
        print("✅ All skills valid!")
        print(f"✅ {valid_count}/{total_skills} skills valid")
        # Update skills count for README badge
        count_file = repo_root / 'skills-count.json'
        count_file.write_text(f'{{"total_skills": {total_skills}}}\n')
        print(f"Updated skills-count.json with {total_skills} skills")
        sys.exit(0)

if __name__ == '__main__':
    main()
