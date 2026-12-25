# P15: Calibrate Diff-Review Lifecycle Hook Guidance in `supernature`

## Scope
- **Goal:** Review `Lifecycle Hooks` in `skills/supernature/SKILL.md` (`#L27`) so agents do not propose overly aggressive always-on diff-review hooks (e.g., on every non-trivial change/commit) when proportional triggers (on-demand only, multi-file plan closure, pre-release, or existing project review rules) fit better.
- **Non-Goals:** Changing `### 🔀 Diff Review` check criteria (`#L43-L45`), mandating one hook cadence for all repos, or modifying `supernature-plan`.
- **Files:** `skills/supernature/SKILL.md` (and `AGENTS.md` if this repo's own hook is adjusted)

## Steps
1. Review `skills/supernature/SKILL.md#L27` with the user and decide how to frame hook cadence (e.g., default to low-ceremony triggers such as plan closure or pre-release, allow omitting always-on diff-review hooks, and respect existing repo code-review rules before adding a new bullet).
2. Update `skills/supernature/SKILL.md#L27` (and `AGENTS.md` if needed).
3. Close `P15` by deleting `.planning/P15-review-diff-review-hook-aggression.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- `AGENTS.md` / `README.md` doc sync if affected; otherwise no docs affected.
