# Authoring Guide: Writing Production-Grade Skills

This guide teaches you how to write high-quality `SKILL.md` files that meet the standards of this repository.

## Philosophy

Every skill in this repo is treated as **production software**. An agent following your instructions should produce reliable, secure, accessible, and maintainable results — every time.

- Be **precise** and **concrete**.
- Never be vague.
- Include **realistic, copy-pasteable** examples.
- Anticipate failure modes.
- Make verification unambiguous.

## Anatomy of an Excellent SKILL.md

### Frontmatter (Critical)

```yaml
---
name: my-excellent-skill
description: Creates a production-ready X from a Y description. Use when you need to scaffold Z with best practices for A, B, and C.
license: Apache-2.0
compatibility: Claude Code, Codex, Gemini CLI
metadata:
  author: your-name
  version: "1.0"
  category: web-development
  tags: react, typescript, components
---
```

**Rules**:
- `name`: exact match to folder name. `^[a-z0-9]+(-[a-z0-9]+)*$`
- `description`: 1-1024 chars. This is the **activation trigger**. Make it keyword-rich. Say **what** it does + **when** to use it.
- Always include `license: Apache-2.0`

### Overview

1-2 sentences that a human (or agent) can read to understand the skill at a glance.

### When to Use This Skill

Bullet list of **specific, observable conditions**.

Good:
- "You are asked to create a new React functional component with TypeScript"
- "The user provides a wireframe or verbal description of a UI element"
- "You need to generate production code, not a prototype"

Bad:
- "When building UIs"
- "For frontend work"

### Prerequisites

List **everything** that must be true before the steps can succeed:

- Tools that must be installed (`node >= 18`, `docker`, `kubectl`)
- Environment variables or auth (`OPENAI_API_KEY`, GitHub token with `repo` scope)
- File structure that must exist (Next.js app router project, existing `src/components/`)
- Permissions (write access to certain directories)

If a prerequisite is "the project must use Tailwind", say so explicitly.

### Steps

This is the heart of the skill. Numbered list of **imperative, concrete actions**.

**Good example**:
1. Create a new file at `src/components/UserCard.tsx` with the following content: (full code block)
2. Run `npm install @types/react` if not already present.
3. Add the component to Storybook by creating `src/components/UserCard.stories.tsx` with this exact story:
4. Update `tsconfig.json` to include the new path alias if your project uses them.

**Bad**:
1. Create the component file.
2. Make sure it has TypeScript.
3. Add some tests.

Every step must be something an agent can execute without guessing.

### Examples

**Always include at least one full worked example.**

Format:

**Example 1: Create a data table component**
**User request**: "Build a sortable, paginated user table with row selection"

**Input provided to skill** (or the prompt context):
```
Component name: UserTable
Props: users: User[], onRowSelect?: (ids: string[]) => void
Features: sorting by any column, client-side pagination (10 per page), checkbox selection
Styling: Use Tailwind, match existing design system (neutral colors)
```

**Expected output** (what the agent should produce):
```tsx
// full component code here
```

Include 2-3 examples when the skill has significant variants (e.g., REST vs GraphQL, different frameworks).

### Edge Cases & Error Handling

List real things that can go wrong and exactly how to handle them:

- "If the user asks for server-side pagination but the backend does not exist yet → generate client-side first + a TODO comment for server integration + instructions for adding an API route."
- "If the description is ambiguous about accessibility → always default to WCAG 2.1 AA and document the choice."
- "If a required dependency is missing → provide the exact install command and verify it succeeded before continuing."

### Verification

How does the agent (or human reviewer) know the skill succeeded?

Examples:
- "Run `npm run build` and confirm zero TypeScript errors and a successful build."
- "Open the generated component in the browser and verify it renders without console errors."
- "Run the skill's generated test file with `npm test` and confirm all tests pass."
- "Use `axe-core` or Lighthouse to verify accessibility score >= 95."

Be measurable.

### References

Link to any `references/` files or external authoritative sources.

## Writing Tips for Each Section

### Description (Trigger)

Make it a strong activation signal:

Good: "Implements JWT authentication with refresh token rotation, httpOnly cookies, and CSRF protection. Use when adding secure login, registration, or session management to a web application using Next.js, Express, or similar."

Bad: "Handles auth."

### Steps

- Start with the highest-leverage action.
- Include exact file paths.
- Paste full code/config when reasonable (under ~100 lines per block is ideal; larger goes to references/).
- Tell the agent **why** a decision was made when it is non-obvious (e.g., "Use httpOnly cookies instead of localStorage because...").
- End with cleanup or next-action suggestions.

### Examples

Make the input realistic — use actual prompts developers give.

Show the **exact** output the skill should produce (or the key parts + "and the rest follows the pattern").

### Edge Cases

Think like a senior engineer who has shipped this 50 times. What always goes wrong the first few times?

### Verification

Prefer automated checks over "look at it and see if it looks good."

## Common Pitfalls to Avoid

1. **Vague steps** — "Improve the code" vs. "Refactor the `handleSubmit` function to use the new `useForm` hook and extract validation into `validateForm.ts`."
2. **Missing prerequisites** — Forgetting to mention that the project must already have Tailwind or Prisma installed.
3. **No error paths** — Every real task has failure modes.
4. **Stubs / placeholders** — Never write "TODO: fill in the component here". Provide complete, working instructions.
5. **Agent-specific syntax** — Do not write "In Claude, do X". Write universal instructions.
6. **Too many lines in SKILL.md** — If it exceeds ~450 lines, extract long code blocks or templates into `references/`.
7. **Hardcoded secrets** — Use `YOUR_API_KEY_HERE`, never real keys.

## Reference Files Best Practices

When you create `references/`:

- Name files clearly: `jwt-best-practices.md`, `tailwind-token-template.json`, `owasp-api-checklist.md`
- Keep them focused — one topic per file.
- Reference them from the main SKILL.md with relative links: `[JWT Security Checklist](references/jwt-best-practices.md)`

## Testing Your Skill

Before submitting:

1. Run `python scripts/validate.py` — must pass with zero errors.
2. Manually follow the entire skill as if you were the agent (copy-paste every step).
3. Feed the skill description + a realistic user request to Claude Code / Codex / Gemini and observe the output.
4. Check line count: `wc -l skills/<category>/<name>/SKILL.md` (should be >= 50, typically 150-350 for good skills).
5. Verify no real secrets with `grep -r "sk-" .` or similar patterns.

## Submission Checklist

- [ ] Folder name = `name:` in frontmatter
- [ ] All required frontmatter fields present
- [ ] All 7 body sections present with real content
- [ ] >= 50 lines
- [ ] At least 1 complete worked example
- [ ] Concrete, imperative steps
- [ ] No vague language
- [ ] No hardcoded secrets
- [ ] Local validation passes
- [ ] Tested with at least one real agent
- [ ] PR template filled out

## Getting Help

- Open a `new_skill_request` issue with your idea before writing if unsure about category or scope.
- Look at existing high-quality skills in the same category for patterns (e.g., study `react-component-generator` and `auth-flow-builder` for web skills).
- Ask in discussions or PR comments.

Thank you for contributing production-grade skills!
