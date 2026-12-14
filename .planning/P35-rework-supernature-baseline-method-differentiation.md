# 📜 P35 — Rework `supernature-baseline` for Method Differentiation (Sub-Plan of `P27`)

## Context

- **Problem:** Initial evaluation (`P32`) identified two method-differentiation gaps in [skills/supernature-baseline/SKILL.md](../skills/supernature-baseline/SKILL.md):
  1. The title and trigger pair **Bootstrap & Audit** (`# 📜 Agentic Baseline (Bootstrap & Audit)`), yet the body only specifies greenfield authoring rules—there is no explicit **Audit** mode distinguishing read-only compliance inspection of an existing `AGENTS.md` (surfacing missing SSoT/invariants/commands or budget violations) from greenfield **Bootstrap**.
  2. Section 5 (`Incremental checks`) uses `checks` loosely across deterministic tests, static linters, and verification steps.
- **Scope:** Rework `skills/supernature-baseline/SKILL.md` (and mirror frontmatter in `.agents/skills/supernature-baseline/SKILL.md`) against the harmonized 5-method taxonomy codified in `P33` (`docs/skill-review.md`) while keeping the skill compact (`~30–60` lines) and zero-coupled to `.planning/`. Coordinate with `P29` (staged gap remediation on audit).
- **Non-Goals:**
  - Do not introduce `.planning/` coupling or duplicate prose from `supernature-sdlc`.
  - Do not modify other skills in this Plan.
- **Codebase Anchors:** `skills/supernature-baseline/SKILL.md`, `.agents/skills/supernature-baseline/SKILL.md`, `docs/skill-review.md` (updated by `P33`), `skills/supernature-sync/migration.md` (`## Unreleased`), `README.md`.

## Technical Plan & Constraints

- **Prerequisite:** Execute `P33` first so `docs/skill-review.md` is the SSoT for the 5-method taxonomy.
- **Target Refinements in `skills/supernature-baseline/SKILL.md`:**
  1. **Explicit Bootstrap vs. Audit Mode (§1):** State clearly that **Bootstrap** authors a new `AGENTS.md` from §1–§5 (confirming global-vs-repo placement), whereas **Audit** inspects an existing `AGENTS.md` against §1–§4 invariants (`<= 150` lines, SSoT hierarchy, hard invariants, canonical commands, zero duplication), reports concrete gaps first, and confirms edits before modifying.
  2. **Sharpen Verification Wording (§5):** Clarify `Incremental verification` (narrowest deterministic test, syntax, or lint check per unit) rather than generic `checks`.
- **Open Design Decisions:** None.

## Implementation Checklist

1. Verify `P33` is completed and rework `skills/supernature-baseline/SKILL.md` to separate Bootstrap vs. Audit mode and sharpen §5 verification wording (keeping `<= 60` lines).
2. Mirror any frontmatter `description` change in `.agents/skills/supernature-baseline/SKILL.md`.
3. Doc-Sync `skills/supernature-sync/migration.md` (`## Unreleased`) and `README.md` / `docs/skill-review.md` if summaries change.
4. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
5. Archive `P35` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-baseline/SKILL.md` remains compact (`~30–60` lines).
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-baseline/SKILL.md`, `.agents/skills/supernature-baseline/SKILL.md`, `skills/supernature-sync/migration.md`, `README.md` (if affected).
