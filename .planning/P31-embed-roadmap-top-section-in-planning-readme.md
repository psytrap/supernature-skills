# 🗺️ P31 — Embed Optional Roadmap as Top Section in `.planning/README.md`

## Context

- **Problem:** [skills/supernature-planning/SKILL.md](../skills/supernature-planning/SKILL.md) currently places optional roadmapping in a separate `.planning/ROADMAP.md` file linked from `.planning/README.md`, and this repository currently keeps its roadmap in `.planning/ROADMAP.md`. Keeping the roadmap as a separate file splits planning visibility across two files when the roadmap should live directly as the top section of `.planning/README.md` above the flat open-Plans table.
- **Scope:**
  - Update `skills/supernature-planning/SKILL.md` (and its forwarding shim `.agents/skills/supernature-planning/SKILL.md`) so opt-in roadmapping lives as a top `## 🗺️ Roadmap` section inside `.planning/README.md` above the flat `| Plan | Summary |` table (no separate `.planning/ROADMAP.md` file).
  - Update `skills/supernature-planning/tests/test_check_plan_index.py` (`test_roadmap_coexists_with_flat_table_index`) to verify an inline `## 🗺️ Roadmap` top section using bare Plan IDs passes `check_plan_index.py` 1:1 parity.
  - Move this repository's roadmap from `.planning/ROADMAP.md` into the top section of `.planning/README.md` and remove `.planning/ROADMAP.md`.
  - Doc-Sync `README.md`, `docs/skill-review.md`, `skills/supernature-sync/migration.md` (`## Unreleased`), and open Plan `P21`.
- **Non-Goals:**
  - Do not change `skills/supernature-planning/scripts/check_plan_index.py` logic (bare Plan IDs like `` `P02` `` inside `## 🗺️ Roadmap` already pass 1:1 link parity without modification).
  - Do not use relative `./P<NN>-*.md` links inside the `## 🗺️ Roadmap` section (keep bare Plan IDs only so `check_plan_index.py` never sees duplicate links and archival never breaks links).
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `skills/supernature-planning/SKILL.md` (lines 5, 8, 32, 61–67), `.agents/skills/supernature-planning/SKILL.md` (lines 5, 8), `skills/supernature-planning/tests/test_check_plan_index.py` (lines 173–192), `.planning/README.md`, `.planning/ROADMAP.md`, `README.md` (line 9), `docs/skill-review.md` (line 20), `skills/supernature-sync/migration.md`, `.planning/P21-lifecycle-walkthrough-skill-testing.md` (line 20).

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Top Section in `.planning/README.md`:** Opt-in roadmapping is active if and only if a `## 🗺️ Roadmap` top section exists in `.planning/README.md` above the flat `| Plan | Summary |` table (e.g., under `## 📋 Open Plans`). No separate `.planning/ROADMAP.md` file.
  2. **Bare Plan IDs Only in Roadmap:** The `## 🗺️ Roadmap` section records goals, coarse dependencies, and bare Plan IDs (e.g., `` `P02` ``), never relative `./P*.md` links or archive links, keeping `check_plan_index.py` 1:1 parity intact.
  3. **Stateless & Approval Invariants Preserved:** Adding or updating `## 🗺️ Roadmap` never authorizes Plan execution and never introduces `Status:`/`Progress:` metadata into open Plans; sync `## 🗺️ Roadmap` when completing or archiving a Plan if the section exists.
- **Open Design Decisions:** None.
- **Constraints:**
  - Keep `skills/supernature-planning/SKILL.md` compact and within all `docs/skill-review.md` §4 checks.
  - Note in `skills/supernature-sync/migration.md` (`## Unreleased`) that any downstream repo with an existing `.planning/ROADMAP.md` can merge it into `.planning/README.md` as the top section and delete `.planning/ROADMAP.md`.

## Implementation Checklist

1. Update `skills/supernature-planning/SKILL.md` (frontmatter `description`, `Mandatory Doc-Sync`, and `## 🗺️ Optional Roadmapping`) and `.agents/skills/supernature-planning/SKILL.md` (frontmatter `description`) to specify the top `## 🗺️ Roadmap` section inside `.planning/README.md` (no separate `.planning/ROADMAP.md`).
2. Update `skills/supernature-planning/tests/test_check_plan_index.py` (`test_roadmap_coexists_with_flat_table_index`) to test an inline `## 🗺️ Roadmap` top section with bare Plan IDs above the `| Plan | Summary |` table in `.planning/README.md`.
3. Move the roadmap content from `.planning/ROADMAP.md` into a top `## 🗺️ Roadmap` section in `.planning/README.md` (above `## 📋 Open Plans`), remove the `[ROADMAP.md](./ROADMAP.md)` pointer, and delete `.planning/ROADMAP.md` via `git rm`.
4. Doc-Sync `README.md` (line 9), `docs/skill-review.md` (line 20), `skills/supernature-sync/migration.md` (`## Unreleased`), and `.planning/P21-lifecycle-walkthrough-skill-testing.md` (line 20).
5. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
6. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `test ! -e .planning/ROADMAP.md` exits `0`.
- `grep -rn 'ROADMAP\.md' skills/ .agents/ docs/ README.md .planning/README.md .planning/P21* || true` returns empty (excluding any optional historical/migration note in `skills/supernature-sync/migration.md`).
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v` exits `0` (all tests pass).
- `docs/skill-review.md` §4 leak grep, `.planning/` coupling grep, and symlink check all return empty.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-planning/SKILL.md`, `.agents/skills/supernature-planning/SKILL.md`, `skills/supernature-planning/tests/test_check_plan_index.py`, `.planning/README.md`, `README.md`, `docs/skill-review.md`, `skills/supernature-sync/migration.md`, `.planning/P21-lifecycle-walkthrough-skill-testing.md`.
