# 🔢 P19 — Adopt Pseudo-SemVer (`vX.Y`) & Per-Release Migrations

## Context

- **Problem:** [docs/releasing.md](../docs/releasing.md), [CHANGELOG.md](../CHANGELOG.md), [skills/supernature-sync/SKILL.md](../skills/supernature-sync/SKILL.md), [README.md](../README.md), and [docs/skill-review.md](../docs/skill-review.md) currently define `vX.Y` strictly as `X` (Breaking, mandatory `#### Migration` block) and `Y` (Compatible, never requiring migration), and limit `supernature-sync` Step 6 to scanning `Migration` blocks only when `X` increases. The project instead uses pseudo-SemVer where `X` denotes major changes, `Y` denotes development iterations, and any release (`X` or `Y`) may carry an optional `#### Migration` block when downstream action is needed.
- **Scope:** Update the versioning and migration contract across all affected repository docs and `skills/supernature-sync/SKILL.md` so:
  - `vX.Y` is documented as pseudo-SemVer (`X` = major changes, `Y` = development iterations).
  - Any release (`X` or `Y`) may include an optional `#### Migration` block in `CHANGELOG.md` whenever downstream action beyond copying skill files is required.
  - `supernature-sync` Step 6 scans every numeric `## v<X>.<Y>` release strictly after installed `X.Y` up to and including target `X.Y` for any `Migration` blocks and confirms each step with the user.
- **Non-Goals:**
  - Do not introduce 3-part SemVer (`vX.Y.Z`) or frontmatter `version:` fields inside `skills/*/SKILL.md`.
  - Do not alter the `VERSION` file format (`X.Y-<short-hash>`) or the `## Release Template` skip rule.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `docs/releasing.md` (lines 7–11, 25), `CHANGELOG.md` (lines 3–6, 24, 36), `skills/supernature-sync/SKILL.md` (lines 4–8, 31), `README.md` (lines 12, 25), `docs/skill-review.md` (line 23).

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Pseudo-SemVer Semantics (`vX.Y`):** `X` = major changes; `Y` = development iterations.
  2. **Optional Per-Release Migrations:** Any release (`X` or `Y`) may include a `#### Migration` block in `CHANGELOG.md` with numbered steps (each requiring explicit user confirmation) whenever downstream action beyond copying skill files is needed (e.g., skill rename/removal, `AGENTS.md` trigger contract change, or artifact layout/CLI breaking change). Releases requiring only file sync omit the `#### Migration` block.
  3. **`supernature-sync` Range Scan:** Skip on fresh installs and when installed `X.Y` equals target `X.Y`. On updates where target `X.Y` is newer than installed `X.Y` (comparing numeric `(X, Y)` tuples), read all `Migration` blocks under numeric `## v<X>.<Y>` headings in `(installed X.Y, target X.Y]` in upstream `CHANGELOG.md` (ignoring `## Release Template`), show each step, and execute each step only after explicit user confirmation.
- **Open Design Decisions:** None.
- **Constraints:**
  - Preserve `skills/supernature-sync/SKILL.md` compactness (~30–60 lines) and all `docs/skill-review.md` hard invariants (zero leaks, zero `.planning/` coupling, harness-agnostic phrasing, human-gated mutations).
  - Keep `VERSION` format `X.Y-<short-hash>` unchanged (fallback `0.0` if unreleased; when both installed and target are `0.0`, no numeric release heading is in range).

## Implementation Checklist

1. Update `docs/releasing.md` §`Catalog Versioning (vX.Y)` to define pseudo-SemVer (`X` = major changes, `Y` = development iterations) with optional `#### Migration` blocks on any release requiring downstream action, and update §`Release Checklist` item 3 accordingly.
2. Update `CHANGELOG.md` top format summary (`X` = major changes, `Y` = development iterations, optional `#### Migration` block), update `## Release Template` heading from `#### Migration (Breaking X Releases Only)` to `#### Migration (Optional — When Downstream Action Is Required)`, and align the `## Unreleased` `supernature-sync` bullet.
3. Update `skills/supernature-sync/SKILL.md` frontmatter `description` and Step 6 (`Release Migrations (Human Gate)`) to scan all numeric `## v<X>.<Y>` headings strictly after installed `X.Y` through target `X.Y` (numeric `(X, Y)` comparison, skipping fresh installs and `## Release Template`) for any `Migration` blocks.
4. Doc-Sync `README.md` (lines 12 and 25) and `docs/skill-review.md` (line 23) to replace `breaking X migrations` / `breaking (X) migration steps` / `human-gated breaking migrations` with pseudo-SemVer / per-release migration phrasing.
5. Run all `docs/skill-review.md` §4 deterministic checks and confirm `supernature-sync/SKILL.md` stays within soft size targets.
6. Commit implementation + Doc-Sync atomically (`docs(release): adopt pseudo-SemVer and per-release migrations (P19)`).
7. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v` exits `0`.
- `docs/skill-review.md` §4 checks pass:
  - `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
  - `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning || true` returns empty.
  - `find .agents/skills -type l || true` returns empty.
  - `wc -lw skills/supernature-sync/SKILL.md` remains concise (~30–60 lines).
- `grep -rnE 'Breaking `X`|breaking `X`|breaking \(`X`\)' docs/ CHANGELOG.md README.md skills/ || true` returns empty.
- `git status --short` is empty after implementation and archival commits.
- Doc-Sync targets: `docs/releasing.md`, `CHANGELOG.md`, `README.md`, `docs/skill-review.md`, `skills/supernature-sync/SKILL.md`.
