# 📋 P29 — Refine `supernature-sdlc` to Suggest Plans for Missing Documents

## Context

- **Problem:** When [skills/supernature-sdlc/SKILL.md](../skills/supernature-sdlc/SKILL.md) audits a repository and finds multiple missing or undefined SDLC aspect documents, its current wording focuses on confirming method choices and writing documentation immediately. In practice, authoring missing lifecycle docs often involves non-trivial architectural or process decisions that are better staged as separate follow-up plans rather than written all at once.
- **Scope:** Add a concise rule to `skills/supernature-sdlc/SKILL.md` instructing the agent to suggest creating follow-up plans (or tracked work items via the repository's existing planning workflow) for missing or undefined aspect documents before offering to draft them immediately.
- **Non-Goals:**
  - Do **not** introduce any hard `.planning/` path or `supernature-planning` skill name inside `skills/supernature-sdlc/SKILL.md` (must preserve `docs/skill-review.md` §2 Modularity & Coupling invariant).
  - Do not turn `supernature-sdlc` into a planning or work-tracking skill (preserve §Boundary Separation).
  - Do not modify other skills in this Plan.
- **Codebase Anchors:** `skills/supernature-sdlc/SKILL.md` (lines 17, 30–36), `docs/skill-review.md` (§2 Modularity & Coupling, §4 Deterministic Checks), `skills/supernature-sync/migration.md` (`## Unreleased`).

## Technical Plan & Constraints

- **Generic Phrasing Constraint (Zero Coupling):**
  - Refer generically to *"follow-up plans or tracked work items (using the repository's planning workflow if present)"* — never `.planning/` or `supernature-planning`.
- **Target Placement in `skills/supernature-sdlc/SKILL.md`:**
  - Add a compact 1–2 line rule under `## 🎯 Layout, Sync & Delegation Rules` (e.g., **Staged Gap Remediation:** When an audit uncovers missing or undefined aspect documentation requiring non-trivial decisions, suggest creating follow-up plans or tracked work items via the repository's planning workflow rather than authoring all missing documents at once; confirm whether the user wants plans or immediate drafting).
- **Open Design Decisions:**
  1. **Trigger Threshold:** Suggest follow-up plans for *any* missing SDLC document vs. only when multiple aspects are missing or require non-trivial method/design decisions.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (any missing doc vs. multi-aspect / non-trivial threshold).
2. Update `skills/supernature-sdlc/SKILL.md` with the concise staged-remediation rule (keeping total length compact and zero-coupled to `.planning/`).
3. Doc-Sync `skills/supernature-sync/migration.md` (`## Unreleased`) and verify whether `README.md` or `docs/skill-review.md` need updates (or record `No documentation affected` with rationale).
4. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
5. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-sdlc/SKILL.md` remains compact (`~30–60` lines).
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-sdlc/SKILL.md`, `skills/supernature-sync/migration.md`.
