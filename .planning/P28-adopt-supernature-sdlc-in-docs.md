# 📋 P28 — Adopt `supernature-sdlc` Documentation Contract in `docs/`

## Context

- **Problem:** This repository has strong release and review docs (`docs/releasing.md`, `docs/skill-review.md`, `README.md`, `AGENTS.md`), but has not yet been audited against all five aspects mandated by `skills/supernature-sdlc/SKILL.md` (Specification; Architecture & Structure; Coding & Implementation; Testing & Code Review; Release, CI/CD & Operations), does not record explicit `N/A` rationales for inactive sub-parts (e.g., CI pipelines, runtime Operations), and does not include the required explicit **Security** gap notice.
- **Scope:** Apply `supernature-sdlc` to this repository's `docs/` via human-in-the-loop layout selection, mapping existing repository files as SSoT without duplicating prose, filling any small missing gaps (stdlib-only Python dependency policy, explicit `N/A` rationales), and recording the explicit Security gap notice.
- **Non-Goals:**
  - Do not duplicate existing prose from `README.md`, `AGENTS.md`, `docs/skill-review.md`, or `docs/releasing.md`.
  - Do not fabricate CI workflows or runtime Operations docs where none exist (record explicit `N/A` rationales instead).
  - Do not wire up `.agents/skills/` shims or `AGENTS.md` baseline rules (tracked in `P12`).
- **Codebase Anchors:** `skills/supernature-sdlc/SKILL.md`, `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`.

## Technical Plan & Constraints

- **Current 5-Aspect Coverage Audit:**
  1. **Specification:** Partially covered in `README.md`, `docs/releasing.md` (versioning + managed `AGENTS.md` contract), and `docs/skill-review.md` (§2 hard invariants).
  2. **Architecture & Structure:** Covered in `README.md` (`## 📂 Repository Structure`), `AGENTS.md` (Product vs. Runtime boundary), and `docs/skill-review.md` (§1 Skill Boundary & SSoT Ownership).
  3. **Coding & Implementation:** Partially covered in `docs/skill-review.md` (§2 stdlib-first Python scripts, `chmod +x`, `--help`, Markdown soft targets); zero external runtime dependencies.
  4. **Testing & Code Review:** Covered in `docs/skill-review.md` (§3 Dry Run, §4 Deterministic Checks, §5 Dispositions) + `skills/supernature-planning/tests/test_check_plan_index.py`; runtime integration tier `N/A` for static catalog.
  5. **Release, CI/CD & Operations:** Release flow in `docs/releasing.md`; CI pipelines and runtime Operations currently `N/A`.
  6. **Explicit SDLC Gap — Security:** Missing; must be stated explicitly.
- **Open Design Decisions:**
  1. **Documentation Layout:** Add one compact `docs/sdlc.md` SSoT index mapping all 5 aspects to existing docs + `N/A` rationales + Security gap notice (recommended, zero duplication) vs. create separate per-aspect `docs/*.md` files.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (`docs/sdlc.md` SSoT map vs. separate per-aspect `docs/*.md` files).
2. Create the chosen `docs/` file(s) covering all 5 aspects (linking existing SSoT files without duplicating prose), explicit `N/A` rationales, and the explicit Security gap notice.
3. Doc-Sync `README.md` (`## 📂 Repository Structure`) to link the new doc(s).
4. Run all `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, symlink/leak/coupling greps) and commit implementation + Doc-Sync atomically.
5. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- All 5 SDLC aspects + explicit `N/A` rationales + explicit Security gap notice are discoverable from `docs/` and linked from `README.md` with zero duplicated prose.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `docs/sdlc.md` (or chosen `docs/*.md`), `README.md`.
