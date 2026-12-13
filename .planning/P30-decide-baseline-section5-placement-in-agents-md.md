# ⚡ P30 — Decide `supernature-baseline` §5 Standing Session-Hygiene Placement in `AGENTS.md`

## Context

- **Problem:** [skills/supernature-baseline/SKILL.md](../skills/supernature-baseline/SKILL.md) (§1 & §5) defines five standing session-hygiene rules (atomic writes, incremental checks, minimal narration & resume, progress tracking for `3+` steps, and subagent summary caps) and requires a human decision on whether to embed them in root `AGENTS.md` (self-contained for external contributors/cloud agents) or keep them in user-global rules only (avoiding double-loading). This decision was deferred from `P12` so shim wiring and core `AGENTS.md` baseline sections could proceed independently.
- **Scope:** Decide whether this public repository's `AGENTS.md` should embed `supernature-baseline` §5 standing session-hygiene rules (and whether to place them inside the managed `<!-- supernature-skills:start/end -->` block or keep them omitted in favor of user-global rules), then apply the chosen outcome cleanly.
- **Non-Goals:**
  - Do not modify `skills/supernature-baseline/SKILL.md` (only decide and apply placement for this repository's `AGENTS.md`).
  - Do not exceed the `150`-line root `AGENTS.md` token budget.
- **Codebase Anchors:** `AGENTS.md`, `skills/supernature-baseline/SKILL.md` (§1 & §5), `.planning/P12-dogfood-from-scratch-skills.md`, `.planning/P25-evaluate-unified-skill-activation-triggers.md`.

## Technical Plan & Constraints

- **Options:**
  1. **Embed in `AGENTS.md` (Recommended for a public repo):** Adds ~6 compact lines (keeping `AGENTS.md` well under `150` lines) so external contributors and cloud agents inherit the same execution-hygiene rules without user-global config.
  2. **Omit from `AGENTS.md` (User-global only):** Prevents double-loading for maintainers who already keep standing habits in user-global rules; document nothing extra in `AGENTS.md`.
- **Open Design Decisions:**
  1. **Placement:** Embed §5 standing rules in `AGENTS.md` vs. keep in user-global rules only (omit from `AGENTS.md`).

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (embed in `AGENTS.md` vs. omit).
2. If embedding is chosen, add the concise 5-bullet §5 standing session-hygiene block to `AGENTS.md` (verifying `wc -l AGENTS.md <= 150` and zero duplication with existing sections).
3. Doc-Sync `README.md` if affected (or record `No documentation affected` with rationale), run `check_plan_index.py` and `unittest`, and commit atomically if files changed.
4. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -l AGENTS.md` is `<= 150` lines.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `AGENTS.md` (if embedded), or `No documentation affected` with rationale.
