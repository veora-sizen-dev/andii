# Vendor audit

Audit date: 2026-12-10.

| Vendor | Source | Review | Decision |
|---|---|---|---|
| find-skills | https://github.com/vercel-labs/skills | Read shipped SKILL.md; no credential requests, secret collection, obfuscated commands, or hidden scripts observed. CLI installation is documented and user-visible. | PASS with approval gate |
| academic-deep-research | https://github.com/kesslerio/academic-deep-research-skill | Read shipped SKILL.md, README, quickref, references, and LICENSE; methodology uses native research tools and approval checkpoints; no credential exfiltration or hidden commands observed. | PASS with approval gate |

No vendor was installed with credentials. The package still requires a fresh audit before a future install because upstream content can change.
