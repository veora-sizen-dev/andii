# automation-integrations-tools

Setup utilities, external tool integrations, upload workflows, package setup helpers, and operational automation skills.

## Included skills

- **plugin-creator**
  - Original path: `.system/plugin-creator`
  - New path: `organized-skills/automation-integrations-tools/.system/plugin-creator`
  - Purpose: Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. Use when Codex needs to create a new personal plugin, add optional plugin structure, generate or update marketplace entries for plugin ordering and availability metadata, or update an existing local plugin during development with the CLI-driven cachebuster and reinstall flow.
  - Detected references/dependencies: brand, handoff, skill-creator
- **skill-installer**
  - Original path: `.system/skill-installer`
  - New path: `organized-skills/automation-integrations-tools/.system/skill-installer`
  - Purpose: Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).
- **grill-me**
  - Original path: `grill-me`
  - New path: `organized-skills/automation-integrations-tools/grill-me`
  - Purpose: A relentless interview to sharpen a plan or design.
  - Detected references/dependencies: design, grilling

## Original skill names if renamed or moved

No SKILL.md `name` values were intentionally changed. Skills were copied into this category while preserving original folder contents and filenames.

## Notes about preserved behavior

All original files, references, scripts, templates, and documentation inside each skill directory were copied without destructive summarization. Original source skill folders remain in place.
