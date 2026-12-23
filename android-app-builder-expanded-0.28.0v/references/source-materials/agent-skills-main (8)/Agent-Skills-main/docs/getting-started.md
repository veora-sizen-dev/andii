# Getting Started with AI Skills

This guide will help you install the AI Skills collection and start using production-grade skills with your favorite AI coding agent.

## What Are Agent Skills?

Agent Skills are self-contained, executable instruction sets (in `SKILL.md` files) that AI agents can discover, load, and follow to perform complex, repeatable tasks reliably.

They follow the open [Agent Skills specification](https://agentskills.io/specification).

Benefits:
- Consistent, high-quality output across different agents
- Reusable patterns for common engineering tasks
- Versioned and validated like production code
- Community-maintained best practices

## Prerequisites

- An AI coding agent that supports the Agent Skills format:
  - Claude Code (Anthropic)
  - Codex CLI (OpenAI)
  - Gemini CLI (Google)
  - Cursor, Windsurf, or other compatible tools (via custom instructions or plugins)
- Git (for cloning or installing via the skills CLI)
- Python 3.10+ (only for local validation)

## Quick Install (Recommended)

The easiest way is using the official `skills` CLI (when published):

```bash
npx skills add your-org/ai-skills
# or
npm install -g @agentskills/cli
skills add your-org/ai-skills
```

This will:
- Clone or link the skills into your agent's skill directory
- Make all 115+ skills available for automatic activation

## Manual Install

1. Clone the repository:

```bash
git clone https://github.com/your-org/ai-skills.git
cd ai-skills
```

2. **For Claude Code**:
   - Copy or symlink the `skills/` directory into `~/.claude/skills/` or your project’s `.claude/skills/`
   - Or add to your Claude Code settings under `skills` paths.

3. **For Codex CLI**:
   - Add the path to your Codex configuration.

4. **For Gemini CLI**:
   - Configure in your Gemini agent settings.

5. **For other agents**:
   - Follow the agent's documentation for loading external skill packs.
   - Many agents support a `skills/` folder in the workspace or user home.

## Verify Installation

After installation, ask your agent:

> "List all available skills from the ai-skills repository and show me the description of the `react-component-generator` skill."

The agent should be able to:
- Enumerate skills by category
- Load and follow the full `SKILL.md` for any skill
- Use the skill when the trigger conditions match

## Using a Skill

Skills activate automatically when your prompt matches the `description` trigger.

**Example**:

You say:
> "Build a production-ready React TypeScript component for a data table with sorting, pagination, and row selection."

The agent should detect the need for `react-component-generator` (or similar) and follow its complete instructions, including:
- Generating the component with proper props interface
- Adding TypeScript types
- Including accessibility attributes
- Providing a Storybook stub
- Suggesting tests

You can also explicitly invoke:
> "Use the react-component-generator skill to create a user profile card component."

## Browsing Available Skills

- Full list: See the [README](../README.md) table and collapsible category sections.
- Detailed index: [docs/category-index.md](category-index.md)
- Individual skills: Browse `skills/<category>/<skill-name>/SKILL.md`

## Updating Skills

```bash
cd ai-skills
git pull origin main
# Re-run your agent's skill reload command (varies by agent)
```

## Next Steps

- Read the [Authoring Guide](authoring-guide.md) if you want to contribute new skills.
- Explore skills in your favorite category (start with `web-development` or `ai-ml` for most developers).
- Open an issue if a skill doesn't work as expected or you have a new skill request.

## Troubleshooting

**Agent doesn't see the skills**
- Ensure the `skills/` directory is in the agent's configured search paths.
- Restart the agent / reload context.
- Check that `SKILL.md` files have valid frontmatter (run `python scripts/validate.py`).

**Skill produces low-quality output**
- The skill may need a more specific trigger in your prompt.
- Some skills work best when you paste relevant context (e.g., existing code, design specs).
- File a bug report with reproduction steps.

**Validation fails locally**
- Run `python scripts/validate.py` and fix reported issues (usually frontmatter or missing sections).

Welcome to the AI Skills ecosystem!
