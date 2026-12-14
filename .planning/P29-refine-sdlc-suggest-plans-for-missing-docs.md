# 📋 P29 — Refine `supernature-sdlc` & `supernature-baseline` to Suggest Follow-Up Plans for Audit Gaps

## Context

- **Problem:** Both [skills/supernature-sdlc/SKILL.md](../skills/supernature-sdlc/SKILL.md) (`## 🔄 Modes: Bootstrap, Audit & Maintenance` -> **Audit**) and [skills/supernature-baseline/SKILL.md](../skills/supernature-baseline/SKILL.md) (`## 🏛️ Part 1 — Repository Contract (AGENTS.md)` -> **Audit**) now report pass/fail coverage gaps first and confirm remediation before editing, but neither explicitly suggests staging non-trivial or multi-item gaps as follow-up plans/tracked work items rather than drafting everything immediately.
- **Scope:** Extend the **Audit (Compliance Check)** rule in both `skills/supernature-sdlc/SKILL.md` and `skills/supernature-baseline/SKILL.md` so the agent suggests creating follow-up plans (or tracked work items via the repository's existing planning workflow, if present) for missing aspect documents or non-trivial contract gaps before offering to remediate them immediately.
- **Non-Goals:**
  - Do **not** introduce any hard `.planning/` path or `supernature-planning` skill name inside `skills/supernature-sdlc/SKILL.md` or `skills/supernature-baseline/SKILL.md` (must preserve `docs/skill-review.md` §2 Modularity & Coupling invariant).
  - Do not turn `supernature-sdlc` or `supernature-baseline` into planning/work-tracking skills.
  - Do not modify other skills in this Plan.
- **Codebase Anchors:** `skills/supernature-sdlc/SKILL.md` (lines 16–20, 37–42), `skills/supernature-baseline/SKILL.md` (lines 16–20), `docs/skill-review.md` (§2 Modularity & Coupling & Method Differentiation, §4 Deterministic Verification Checks), `skills/supernature-setup/migration.md` (`## Unreleased`).

## Technical Plan & Constraints

- **Generic Phrasing Constraint (Zero Coupling):**
  - Refer generically to *"follow-up plans or tracked work items (using the repository's planning workflow if present)"* — never `.planning/` or `supernature-planning`.
- **Target Placements:**
  - `skills/supernature-sdlc/SKILL.md` (`## 🔄 Modes: Bootstrap, Audit & Maintenance` -> **Audit** bullet, line 19): extend the remediation confirmation clause to suggest staging missing/undefined aspect documents as follow-up plans or tracked work items before offering immediate authoring.
  - `skills/supernature-baseline/SKILL.md` (`## 🏛️ Part 1 — Repository Contract (AGENTS.md)` -> **Audit** bullet, line 19): extend the remediation confirmation clause to suggest staging non-trivial `AGENTS.md` contract gaps (e.g., missing SSoT hierarchy, hard invariants, or canonical commands) as follow-up plans or tracked work items before editing.
- **Open Design Decisions:**
  1. **Trigger Threshold:** Suggest follow-up plans for *any* missing document/contract gap vs. only when multiple items are missing or require non-trivial decisions.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (any gap vs. multi-item / non-trivial threshold).
2. Update the **Audit** bullets in `skills/supernature-sdlc/SKILL.md` and `skills/supernature-baseline/SKILL.md` with the concise staged-remediation rule (keeping both files `<= 60` lines and zero-coupled to `.planning/`).
3. Doc-Sync `skills/supernature-setup/migration.md` (`## Unreleased`) and check whether `README.md` or `docs/skill-review.md` need updates (or record `No documentation affected` with rationale).
4. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, `^(version|metadata):` grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
5. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-sdlc/SKILL.md skills/supernature-baseline/SKILL.md` remain compact (`~30–60` lines).
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-sdlc/SKILL.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-setup/migration.md`.
