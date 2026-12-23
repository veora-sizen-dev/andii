# code-quality-testing

Testing, debugging, reviews, merge conflict resolution, refactoring, pre-commit setup, Git guardrails, and code quality workflows.

## Included skills

- **diagnosing-bugs**
  - Original path: `diagnosing-bugs`
  - New path: `organized-skills/code-quality-testing/diagnosing-bugs`
  - Purpose: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
  - Detected references/dependencies: improve-codebase-architecture, prototype
- **git-guardrails-claude-code**
  - Original path: `git-guardrails-claude-code`
  - New path: `organized-skills/code-quality-testing/git-guardrails-claude-code`
  - Purpose: Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.
- **request-refactor-plan**
  - Original path: `mattpocock-skills/skills/deprecated/request-refactor-plan`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/deprecated/request-refactor-plan`
  - Purpose: Create a detailed refactor plan with tiny commits via user interview, then file it as a GitHub issue. Use when user wants to plan a refactor, create a refactoring RFC, or break a refactor into safe incremental steps.
  - Detected references/dependencies: implement
- **diagnosing-bugs**
  - Original path: `mattpocock-skills/skills/engineering/diagnosing-bugs`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/diagnosing-bugs`
  - Purpose: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
  - Detected references/dependencies: improve-codebase-architecture, prototype
- **resolving-merge-conflicts**
  - Original path: `mattpocock-skills/skills/engineering/resolving-merge-conflicts`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/resolving-merge-conflicts`
  - Purpose: Use when you need to resolve an in-progress git merge/rebase conflict.
- **tdd**
  - Original path: `mattpocock-skills/skills/engineering/tdd`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/tdd`
  - Purpose: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
  - Detected references/dependencies: codebase-design, design, implement
- **review**
  - Original path: `mattpocock-skills/skills/in-progress/review`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/in-progress/review`
  - Purpose: Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes — Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/PRD asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to "review since X".
  - Detected references/dependencies: implement, setup-matt-pocock-skills
- **git-guardrails-claude-code**
  - Original path: `mattpocock-skills/skills/misc/git-guardrails-claude-code`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code`
  - Purpose: Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.
- **migrate-to-shoehorn**
  - Original path: `mattpocock-skills/skills/misc/migrate-to-shoehorn`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/migrate-to-shoehorn`
  - Purpose: Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data.
- **setup-pre-commit**
  - Original path: `mattpocock-skills/skills/misc/setup-pre-commit`
  - New path: `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/setup-pre-commit`
  - Purpose: Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.
- **migrate-to-shoehorn**
  - Original path: `migrate-to-shoehorn`
  - New path: `organized-skills/code-quality-testing/migrate-to-shoehorn`
  - Purpose: Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data.
- **request-refactor-plan**
  - Original path: `request-refactor-plan`
  - New path: `organized-skills/code-quality-testing/request-refactor-plan`
  - Purpose: Create a detailed refactor plan with tiny commits via user interview, then file it as a GitHub issue. Use when user wants to plan a refactor, create a refactoring RFC, or break a refactor into safe incremental steps.
  - Detected references/dependencies: implement
- **resolving-merge-conflicts**
  - Original path: `resolving-merge-conflicts`
  - New path: `organized-skills/code-quality-testing/resolving-merge-conflicts`
  - Purpose: Use when you need to resolve an in-progress git merge/rebase conflict.
- **review**
  - Original path: `review`
  - New path: `organized-skills/code-quality-testing/review`
  - Purpose: Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes — Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/PRD asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to "review since X".
  - Detected references/dependencies: implement, setup-matt-pocock-skills
- **setup-pre-commit**
  - Original path: `setup-pre-commit`
  - New path: `organized-skills/code-quality-testing/setup-pre-commit`
  - Purpose: Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.
- **tdd**
  - Original path: `tdd`
  - New path: `organized-skills/code-quality-testing/tdd`
  - Purpose: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
  - Detected references/dependencies: codebase-design, design, implement

## Original skill names if renamed or moved

No SKILL.md `name` values were intentionally changed. Skills were copied into this category while preserving original folder contents and filenames.

## Notes about preserved behavior

All original files, references, scripts, templates, and documentation inside each skill directory were copied without destructive summarization. Original source skill folders remain in place.
