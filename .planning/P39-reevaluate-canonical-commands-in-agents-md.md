# ⚙️ P39 — Re-Evaluate `Canonical Commands` Requirement in `AGENTS.md` & `supernature-baseline` (Deferred)

## Context

- **Problem:** `AGENTS.md` previously duplicated verification commands already documented in `README.md` (`## 🛡️ Verification`) and `docs/skill-review.md` (§4). Removing the `Canonical commands` line from `AGENTS.md` reduces always-on clutter, but creates a mild mismatch with `skills/supernature-baseline/SKILL.md` Part 1 (`### ⚙️ Canonical Commands & Repo Hygiene`), which currently treats canonical commands (or a link to them) as part of the baseline contract.
- **Scope:** After real-world usage and walkthrough testing (`P21`), re-evaluate whether `AGENTS.md` needs a `Canonical commands` line at all, and decide whether `supernature-baseline` Part 1 should make `Canonical Commands` optional (deferring entirely to `README.md` / `docs/` / `Makefile` / `package.json`) or keep it as a required SSoT link.
- **Non-Goals:**
  - Do not re-add duplicated commands to `AGENTS.md` before gathering real usage evidence (`P21` / downstream sessions).
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `AGENTS.md`, `skills/supernature-baseline/SKILL.md` (Part 1 `Canonical Commands & Repo Hygiene`), `docs/skill-review.md` (§4), `README.md` (`## 🛡️ Verification`).

## Technical Plan & Constraints

- **Evaluation Criteria:**
  1. Do cold-session agents reliably discover and run project verification commands from `README.md` / `docs/` / `Makefile` / `package.json` without a pointer in `AGENTS.md`?
  2. If yes, relax `supernature-baseline` Part 1 so `Canonical Commands` in `AGENTS.md` is optional when executable configs or `README.md`/`docs/` already expose them cleanly.
  3. If no, restore a 1-line link-only pointer in `AGENTS.md` (`see docs/skill-review.md §4`) and keep `supernature-baseline` Part 1 strict.
- **Open Design Decisions:** Outcome depends on empirical cold-session usage (`P21` and real-world sessions).

## Implementation Checklist

1. Review cold-session command-discovery friction observed during `P21` and real-world sessions.
2. Decide with the user whether to relax `supernature-baseline` Part 1 (`Canonical Commands` optional) or restore a 1-line SSoT link in `AGENTS.md`.
3. Apply the chosen update, Doc-Sync `skills/supernature-setup/migration.md` if `supernature-baseline` changes, and run `docs/skill-review.md` §4 checks + `check_plan_index.py` + `unittest`.
4. Commit implementation atomically, then archive `P39` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `AGENTS.md` and `skills/supernature-baseline/SKILL.md` Part 1 are mutually consistent (zero audit drift).
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `AGENTS.md` and/or `skills/supernature-baseline/SKILL.md` + `skills/supernature-setup/migration.md`.
