# 🔢 P19 — Adopt Pseudo-SemVer (`vX.Y`) & Skill-Level `migration.md`

## Context

- **Problem:** [docs/releasing.md](../docs/releasing.md), [CHANGELOG.md](../CHANGELOG.md), [skills/supernature-sync/SKILL.md](../skills/supernature-sync/SKILL.md), [README.md](../README.md), and [docs/skill-review.md](../docs/skill-review.md) currently define `vX.Y` strictly as `X` (Breaking, mandatory migration) and `Y` (Compatible, never requiring migration), keep a root `CHANGELOG.md`, and restrict `supernature-sync` Step 6 to scanning migrations only when `X` increases. The project instead uses pseudo-SemVer (`X` = major changes, `Y` = development iterations), allows optional migration steps on any release (`X` or `Y`), and scopes version/migration documentation solely at the sync-skill level in `skills/supernature-sync/migration.md` (no root `CHANGELOG.md`).
- **Scope:**
  - Replace root `CHANGELOG.md` with `skills/supernature-sync/migration.md` (`git mv` + rewrite to avoid changelog semantics).
  - Redefine `vX.Y` as pseudo-SemVer (`X` = major changes, `Y` = development iterations) where any release (`X` or `Y`) may include optional numbered downstream migration steps when action beyond copying skill files is required.
  - Update `skills/supernature-sync/SKILL.md` Step 1 (resolve target `X.Y` from `skills/supernature-sync/migration.md`) and Step 6 (scan every numeric `## v<X>.<Y>` release strictly after installed `X.Y` through target `X.Y` for optional migration steps).
  - Sync `docs/releasing.md`, `README.md`, `docs/skill-review.md` (including excluding `migration.md` from the non-`planning` `.planning/` coupling grep so `supernature-planning` migration notes do not false-positive while `SKILL.md` files stay checked), and open Plans `P17`/`P18`.
- **Non-Goals:**
  - Do not introduce 3-part SemVer (`vX.Y.Z`) or frontmatter `version:` fields inside `skills/*/SKILL.md`.
  - Do not alter the `VERSION` file format (`X.Y-<short-hash>`) or the `## Release Template` skip rule.
  - Do not keep a separate root `CHANGELOG.md`.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `CHANGELOG.md` (to move to `skills/supernature-sync/migration.md`), `skills/supernature-sync/SKILL.md` (lines 4–8, 26, 31), `docs/releasing.md` (lines 7–11, 25–26), `README.md` (lines 12, 25), `docs/skill-review.md` (lines 23, 72), `.planning/P17-pre-publish-privacy-and-history-audit.md`, `.planning/P18-publish-to-github.md`.

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Pseudo-SemVer Semantics (`vX.Y`):** `X` = major changes; `Y` = development iterations.
  2. **Skill-Level `migration.md` (No Root `CHANGELOG.md`):** Move release/migration tracking into `skills/supernature-sync/migration.md` (named `migration.md` rather than `CHANGELOG.md` to avoid conventional changelog semantics) and remove root `CHANGELOG.md`. `skills/supernature-sync/migration.md` holds numeric `## v<X>.<Y>` headings, `## Unreleased`, and `## Release Template`; vendored naturally alongside `supernature-sync` without special exclusion rules.
  3. **Optional Per-Release Migrations:** Any release (`X` or `Y`) may include numbered migration steps whenever downstream action beyond copying skill files is required (e.g., skill rename/removal, `AGENTS.md` trigger contract change, or artifact layout/CLI breaking change). Releases requiring only file sync need no migration steps.
  4. **`supernature-sync` Range Scan:**
     - Step 1 resolves target `X.Y` from the newest numeric `## v<X>.<Y>` heading in upstream `skills/supernature-sync/migration.md` (ignoring `## Release Template`; fallback `0.0` if unreleased).
     - Step 6 skips fresh installs and updates where installed `X.Y` equals target `X.Y`. When target `X.Y` is newer than installed `X.Y` (comparing numeric `(X, Y)` tuples), read migration steps under every numeric `## v<X>.<Y>` heading in `(installed X.Y, target X.Y]` in upstream `skills/supernature-sync/migration.md` (ignoring `## Release Template`), show each step, and execute each step only after explicit user confirmation.
- **Open Design Decisions:** None.
- **Constraints:**
  - Preserve `skills/supernature-sync/SKILL.md` compactness (~30–60 lines) and all `docs/skill-review.md` hard invariants (zero personal/repo leaks, zero `.planning/` coupling in non-`planning` `SKILL.md` files, harness-agnostic phrasing, human-gated mutations).
  - Because `skills/supernature-sync/migration.md` lives under `skills/` and may document `supernature-planning` migration notes mentioning `.planning/`, update `docs/skill-review.md` §4's `.planning/` coupling grep to `--exclude=migration.md` (still checking `skills/supernature-sync/SKILL.md` and all other non-`planning` skill files), and ensure `skills/supernature-sync/migration.md` itself stays free of `/home/`, `psytrap`, `from-scratch`, and harness tool names.

## Implementation Checklist

1. Move `CHANGELOG.md` to `skills/supernature-sync/migration.md` via `git mv`, then rewrite its header and `## Release Template` for pseudo-SemVer (`X` = major changes, `Y` = development iterations) and optional per-release downstream migration steps (avoiding changelog wording).
2. Update `skills/supernature-sync/SKILL.md` frontmatter `description`, Step 1 (resolve target `X.Y` from upstream `skills/supernature-sync/migration.md`), and Step 6 (`Release Migrations (Human Gate)`: scan numeric `## v<X>.<Y>` headings in `(installed X.Y, target X.Y]` in upstream `skills/supernature-sync/migration.md`, ignoring `## Release Template`).
3. Update `docs/releasing.md` §`Catalog Versioning (vX.Y)` and §`Release Checklist` (items 3–4) to define pseudo-SemVer (`X` = major changes, `Y` = development iterations) and reference `skills/supernature-sync/migration.md` instead of root `CHANGELOG.md`.
4. Doc-Sync `README.md` (update `supernature-sync` row, remove root `CHANGELOG.md` entry in `## 📂 Repository Structure`), `docs/skill-review.md` (line 23 `supernature-sync` summary + line 72 `.planning/` coupling grep with `--exclude=migration.md`), and open Plans `P17` and `P18` (replace `CHANGELOG.md` references with `skills/supernature-sync/migration.md`).
5. Run all `docs/skill-review.md` §4 deterministic checks and confirm `supernature-sync/SKILL.md` stays within soft size targets.
6. Commit implementation + Doc-Sync atomically (`docs(release): adopt pseudo-SemVer and skill-level migration.md (P19)`).
7. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `test ! -e CHANGELOG.md && test -f skills/supernature-sync/migration.md` exits `0`.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v` exits `0`.
- `docs/skill-review.md` §4 checks pass:
  - `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
  - `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
  - `find .agents/skills -type l || true` returns empty.
  - `wc -lw skills/supernature-sync/SKILL.md` remains concise (~30–60 lines).
- `grep -rnE 'CHANGELOG\.md|Breaking `X`|breaking `X`|breaking \(`X`\)' docs/ README.md skills/ .planning/P17* .planning/P18* || true` returns empty.
- `git status --short` is empty after implementation and archival commits.
- Doc-Sync targets: `skills/supernature-sync/migration.md`, `skills/supernature-sync/SKILL.md`, `docs/releasing.md`, `README.md`, `docs/skill-review.md`, `.planning/P17-pre-publish-privacy-and-history-audit.md`, `.planning/P18-publish-to-github.md`.
