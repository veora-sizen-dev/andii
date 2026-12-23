# Security Policy

## Supported Versions

We actively maintain the latest version of the AI Skills repository. Security fixes will be applied to the current main branch and released in the next minor/patch version.

| Version | Supported          |
| ------- | ------------------ |
| 1.x.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

The AI Skills repository contains **executable instructions** (SKILL.md files) that AI agents run in user environments. A malicious or poorly written skill could:

- Suggest commands that expose secrets or credentials
- Recommend insecure configurations
- Instruct agents to download or execute untrusted code
- Leak sensitive information in examples or references

**We take security seriously.**

### How to Report

**Please do NOT open a public GitHub issue for security vulnerabilities.**

Instead, report vulnerabilities privately via one of these channels:

1. **GitHub Security Advisory** (preferred): Use the "Report a vulnerability" button on the [Security tab](https://github.com/YOUR-ORG/ai-skills/security/advisories/new) of this repository (once set up).
2. **Email**: Send details to security@your-org.example.com (replace with real contact before publishing).

### What to Include

- Description of the vulnerability
- Affected skill name(s) and file path(s)
- Steps to reproduce (how an agent following the skill could cause harm)
- Potential impact (e.g., secret exposure, RCE, data leak)
- Suggested fix or mitigation (if known)
- Your contact information (for follow-up)

### Response Timeline

- **Acknowledgment**: Within 48 hours
- **Initial assessment**: Within 7 days
- **Fix / mitigation**: We aim to release a fix or updated skill within 14 days for high/critical issues, or 30 days for medium/low
- **Disclosure**: Coordinated disclosure after fix is available (we will credit reporters unless you prefer anonymity)

### Scope

In-scope issues include (but are not limited to):

- Hardcoded secrets, API keys, or credentials in any SKILL.md, script, or reference file
- Instructions that would cause an agent to execute dangerous shell commands without warnings
- Skills that recommend disabling security controls without strong justification and alternatives
- Skills containing prompt injection vectors that could be triggered by user input
- Outdated or vulnerable dependency recommendations in devops/ai-ml skills

Out-of-scope:

- General opinions about skill quality or completeness
- Issues in third-party tools referenced by skills (report to those projects)
- Social engineering or phishing attempts (report to GitHub)

### Safe Skill Authoring Guidelines

All contributors must follow these rules:

- Never include real API keys, tokens, passwords, or secrets in examples
- Use placeholder values like `YOUR_API_KEY`, `example.com`, `user@example.com`
- Warn about dangerous operations (e.g., "This will delete data — ensure you have backups")
- Prefer least-privilege recommendations (e.g., read-only DB users, scoped OAuth tokens)
- For security skills, always include verification steps that do not expose live credentials
- Review all `scripts/` and `references/` files for secrets before committing

Thank you for helping keep the AI agent ecosystem safe!
