# P08: Add Rolling `PLAN.md` Template Suggestion to `from-scratch-plan`

## Scope
- **Goal:** Provide a lightweight template suggestion for the `Rolling PLAN.md` planning level in `from-scratch-plan` (placeholder plan replacing the removed inline `TODO` in `skills/from-scratch-plan/SKILL.md`).
- **Non-Goals:** Changing `.planning/` templates (`references/planning-readme.md` or `references/templates.md`).
- **Files:** `skills/from-scratch-plan/SKILL.md`, `skills/from-scratch-plan/references/` (to be confirmed before execution)

## Steps
1. Design and confirm a minimal stateless `Rolling PLAN.md` template shape with the user.
2. Add the `PLAN.md` template suggestion to `skills/from-scratch-plan/` and sync `README.md` if a new reference file is added.
3. Run `from-scratch` diff/sanity checks, then close `P08` by deleting `.planning/P08-plan-md-template-suggestion.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/from-scratch-plan/` folder.
- Hygiene check (`0` inline `TODO`s in `skills/`, no secrets or personal paths) and `README.md` / `AGENTS.md` doc sync.
