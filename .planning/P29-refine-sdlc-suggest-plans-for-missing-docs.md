# 📋 P29 — Refine `supernature-sdlc` & `supernature-baseline` to Suggest Follow-Up Plans for Gaps

## Context

- **Problem:** When [skills/supernature-sdlc/SKILL.md](../skills/supernature-sdlc/SKILL.md) audits a repository and finds missing SDLC aspect documents, or when [skills/supernature-baseline/SKILL.md](../skills/supernature-baseline/SKILL.md) audits an `AGENTS.md` contract and finds missing invariants, canonical commands, or unresolved global-vs-repo §5 placement decisions, both skills currently bias toward immediate authoring. In practice, resolving missing docs or contract gaps often involves non-trivial project decisions better staged as separate follow-up plans.
- **Scope:** Add a concise staged-remediation rule to both `skills/supernature-sdlc/SKILL.md` and `skills/supernature-baseline/SKILL.md` instructing the agent to suggest creating follow-up plans (or tracked work items via the repository's existing planning workflow) for missing documents or contract gaps before offering to draft them immediately.
- **Non-Goals:**
  - Do **not** introduce any hard `.planning/` path or `supernature-planning` skill name inside `skills/supernature-sdlc/SKILL.md` or `skills/supernature-baseline/SKILL.md` (must preserve `docs/skill-review.md` §2 Modularity & Coupling invariant).
  - Do not turn `supernature-sdlc` or `supernature-baseline` into planning/work-tracking skills.
  - Do not modify other skills in this Plan.
- **Codebase Anchors:** `skills/supernature-sdlc/SKILL.md` (lines 17, 30–36), `skills/supernature-baseline/SKILL.md` (lines 15–19, 37–41), `docs/skill-review.md` (§2 Modularity & Coupling, §4 Deterministic Checks), `skills/supernature-setup/migration.md` (`## Unreleased`).

## Technical Plan & Constraints

- **Generic Phrasing Constraint (Zero Coupling):**
  - Refer generically to *"follow-up plans or tracked work items (using the repository's planning workflow if present)"* — never `.planning/` or `supernature-planning`.
- **Target Placements:**
  - `skills/supernature-sdlc/SKILL.md` (`## 🎯 Layout, Sync & Delegation Rules`): add a compact 1–2 line **Staged Gap Remediation** rule for missing/undefined aspect documents.
  - `skills/supernature-baseline/SKILL.md` (`## 🧭 1. Scope Placement & Contract Layout`): add a compact 1–2 line **Staged Gap Remediation** rule when an audit uncovers missing `AGENTS.md` contract sections, missing canonical commands, or unresolved global-vs-repo §5 placement decisions.
- **Open Design Decisions:**
  1. **Trigger Threshold:** Suggest follow-up plans for *any* missing document/contract gap vs. only when multiple items are missing or require non-trivial decisions.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (any gap vs. multi-item / non-trivial threshold).
2. Update `skills/supernature-sdlc/SKILL.md` and `skills/supernature-baseline/SKILL.md` with the concise staged-remediation rule (keeping both files compact and zero-coupled to `.planning/`).
3. Doc-Sync `skills/supernature-setup/migration.md` (`## Unreleased`) and check whether `README.md` or `docs/skill-review.md` need updates (or record `No documentation affected` with rationale).
4. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
5. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-sdlc/SKILL.md skills/supernature-baseline/SKILL.md` remain compact (`~30–60` lines).
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-sdlc/SKILL.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-setup/migration.md`.
