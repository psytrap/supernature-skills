# P08: Add Rolling `PLAN.md` Template Suggestion to `supernature-plan`

## Scope
- **Goal:** Provide a lightweight template suggestion for the `Rolling PLAN.md` planning level in `supernature-plan` (placeholder plan replacing the removed inline `TODO` in `skills/supernature-plan/SKILL.md`).
- **Non-Goals:** Changing `.planning/` templates (`references/planning-readme.md` or `references/templates.md`).
- **Files:** `skills/supernature-plan/SKILL.md`, `skills/supernature-plan/references/` (to be confirmed before execution)

## Steps
1. Design and confirm a minimal stateless `Rolling PLAN.md` template shape with the user.
2. Add the `PLAN.md` template suggestion to `skills/supernature-plan/` and sync `README.md` if a new reference file is added.
3. Run `supernature` diff/sanity checks, then close `P08` by deleting `.planning/P08-plan-md-template-suggestion.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature-plan/` folder.
- Hygiene check (`0` inline `TODO`s in `skills/`, no secrets or personal paths) and `README.md` / `AGENTS.md` doc sync.
