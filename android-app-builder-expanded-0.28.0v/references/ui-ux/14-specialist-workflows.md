# 14 · UI/UX specialist workflows

Large UI efforts fail when one agent tries to be architect, designer, accessibility auditor and
test engineer at once. This pack splits the work into five specialist briefs
(`assets/ui-ux/agents/`) with explicit inputs, outputs and gates. The orchestrating agent keeps
the plan, sequences the specialists, and owns the final quality scorecard.

## The five specialists

| Agent | Brief | Owns | Gate before handoff |
|---|---|---|---|
| UI/UX Architect | `agents/ui-ux-architect.md` | Information architecture, screen inventory, state model, navigation map | Every screen has states, actions, effects and a destination |
| Design System Engineer | `agents/design-system-engineer.md` | Palette generation, typography/spacing/shape/motion tokens, component library | Token generator runs, contrast test passes, components have previews |
| Adaptive Layout Specialist | `agents/adaptive-layout-specialist.md` | Breakpoints, list-detail, navigation container, folding, insets, large screens | Layout works at 320/600/840/1280dp and 200% font |
| Accessibility Auditor | `agents/accessibility-auditor.md` | Semantics, labels, headings, touch targets, contrast, TalkBack script | Static audit 0 errors, ATF Error clean, manual TalkBack script written |
| Compose Test Engineer | `agents/compose-test-engineer.md` | ViewModel/Compose/screenshot tests, CI wiring, flake control | 42-test-equivalent suite green, baselines committed |

## Sequencing

```
Architect ──screen inventory + state models──▶ Design System ──tokens + components──▶
   Adaptive ──layout contracts──▶ Screens implemented ──▶ Accessibility ──▶ Test Engineer ──▶ Review
```

- **Design System before screens.** Screens built before tokens get hard-coded colors and sizes
  that are expensive to remove.
- **Accessibility before the test pass.** Fixing semantics after writing 20 screenshot baselines
  means re-recording all of them.
- **Test Engineer last, but involved early** to set up the harness (Robolectric offline,
  screenshot dirs) before the first screen lands.

## Handoff contracts

Each specialist returns a short structured report, not a novel:

```markdown
## Handoff: <specialist>
- Scope: <screens/files>
- Decisions: <3–7 bullets with rationale>
- Artifacts: <paths created/modified>
- Evidence: <commands run + results>
- Open risks: <max 3, each with an owner>
- Next specialist needs: <inputs>
```

The orchestrator rejects a handoff without evidence (command output, test counts, screenshot
paths). "Looks good" is not evidence.

## Parallelism

- Design System and Architect can run in parallel once the screen inventory exists.
- Adaptive work needs the component library but not final copy.
- Accessibility and Test Engineering both need implemented screens; they can overlap if the test
  engineer owns the harness and the auditor owns the semantics fixes.
- Do not run two agents on the same files. Split by module or by file set.

## Briefing template (for any specialist)

```markdown
Role: <specialist>
Project: <name>, <modules>, <AGP/Kotlin/Compose versions>
Task: <one paragraph>
Scope (files you may edit): <paths>
Out of scope: <paths>
Inputs: <design doc, existing screens, tokens>
Constraints: native Compose only, no new dependencies unless justified, keep existing behavior
Definition of done: <checklist from the brief>
Evidence required: <commands + outputs>
```

## Quality bar for handoffs

- Build + tests green; no new lint errors.
- Static audit 0 errors.
- Screenshots recorded for phone/tablet/dark/RTL.
- Compose compiler report: no unstable parameters introduced.
- Change manifest updated (files, rationale, tests).

## Escalation

Stop and ask the user when: a design decision changes product behavior, a dependency would be
added, an upstream library is experimental (Navigation 3), or accessibility cannot be satisfied
without a visual change. Otherwise make the smallest defensible decision and record it.
