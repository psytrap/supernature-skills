# 🔄 P37 — Rename `supernature-sync` to `supernature-setup`

## Context

- **Problem:** `supernature-sync` serves as the catalog's primary onboarding entry point (`README.md` bootstrap prompt) as well as its ongoing update/migration/removal workflow, but the name `sync` undersells first-time setup and entry-point discovery.
- **Scope:** Rename `skills/supernature-sync/` to `skills/supernature-setup/` and `.agents/skills/supernature-sync/` to `.agents/skills/supernature-setup/`, update all active repository documentation, contracts, and open Plans to reference `supernature-setup`, and document the rename in `skills/supernature-setup/migration.md` (`## Unreleased`).
- **Non-Goals:**
  - Do not alter the sync/setup workflow semantics (keep the 8-step `VERSION`, `diff` drift guard, human-gated `migration.md`, and managed `AGENTS.md` block behavior intact).
  - Do not modify archived Plans under `.planning/archive/` or rewrite historical `## v0.1 (2026-12-13)` entries in `migration.md`.
- **Codebase Anchors:** `skills/supernature-sync/SKILL.md`, `skills/supernature-sync/migration.md`, `.agents/skills/supernature-sync/SKILL.md`, `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CONCEPT.md`, `.planning/README.md`, and open Plans referencing `supernature-sync` (`P11`, `P18`, `P21`, `P22`, `P23`, `P25`, `P29`, `P36`).

## Technical Plan & Constraints

- **Directory & File Renames (`git mv`):**
  1. `skills/supernature-sync/` -> `skills/supernature-setup/` (`SKILL.md` + `migration.md`).
  2. `.agents/skills/supernature-sync/` -> `.agents/skills/supernature-setup/` (`SKILL.md` repo-local no-op guard).
- **Internal Skill Updates (`skills/supernature-setup/SKILL.md`):**
  - Update frontmatter `name: supernature-setup` and internal references (`/tmp/supernature-setup-XXXXXX`, `/tmp/supernature-setup-backup-XXXXXX`, `.agents/skills/supernature-setup/`, `skills/supernature-setup/migration.md`), keeping `<= 60` lines and zero `.planning/` coupling.
- **Migration Notes (`skills/supernature-setup/migration.md`):**
  - Preserve historical `## v0.1 (2026-12-13)` entries verbatim.
  - Add `### supernature-setup` under `## Unreleased` noting the rename from `supernature-sync`, plus a `#### Migration` note for downstream repos moving from `v0.1` (`supernature-sync` -> `supernature-setup`).
- **Doc & Open-Plan Sweep:**
  - Update `README.md` (skills table, bootstrap URL, repo structure), `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CONCEPT.md`, `.planning/README.md`, and open Plans (`P11`, `P18`, `P21`, `P22`, `P23`, `P25`, `P29`, `P36`).
- **Open Design Decisions:** None.

## Implementation Checklist

1. Rename `skills/supernature-sync/` -> `skills/supernature-setup/` and `.agents/skills/supernature-sync/` -> `.agents/skills/supernature-setup/` via `git mv`.
2. Update `skills/supernature-setup/SKILL.md`, `.agents/skills/supernature-setup/SKILL.md`, and `skills/supernature-setup/migration.md` (`## Unreleased` + `#### Migration` note; preserve `## v0.1`).
3. Update active docs and contracts: `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CONCEPT.md`.
4. Update open Plans (`P11`, `P18`, `P21`, `P22`, `P23`, `P25`, `P29`, `P36`) and `.planning/README.md` (`## 🗺️ Roadmap` + `## 📋 Open Plans`).
5. Run `grep -rn "supernature-sync" --exclude-dir=.git --exclude-dir=archive .` to confirm only intentional historical/migration references remain, and run all `docs/skill-review.md` §4 checks (`wc -lw`, leak grep, `.planning/` coupling grep, `^(version|metadata):` grep, symlink check, `check_plan_index.py`, `unittest`).
6. Commit implementation + Doc-Sync atomically, then archive `P37` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `grep -rn "supernature-sync" --exclude-dir=.git --exclude-dir=archive .` matches only historical `## v0.1` and `#### Migration` lines in `skills/supernature-setup/migration.md`.
- `wc -lw skills/supernature-setup/SKILL.md` remains `<= 60` lines.
- All `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, leak/coupling/version/symlink checks) pass.
- `git status --short` is empty after commits.
- Doc-Sync targets: `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CONCEPT.md`, `skills/supernature-setup/migration.md`, `.planning/README.md`.
