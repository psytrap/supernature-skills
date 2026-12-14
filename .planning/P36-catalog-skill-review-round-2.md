# 🔬 P36 — Catalog Skill Review: Round 2 (Deferred)

## Context

- **Problem:** After `P27` (`P32`–`P35`) established the 5-method taxonomy in `docs/skill-review.md` and reworked `supernature-sdlc` and `supernature-baseline`, upcoming changes (`P18` publish, `P25` unified triggers, `P29` staged gap remediation, `P21` lifecycle walkthrough, `P22` trigger precision matrix, and real-world usage) will evolve the catalog and surface new edge cases or prose drift.
- **Scope:** Run a second periodic full-catalog review and compliance audit across `docs/skill-review.md` and all five `supernature-*` skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-setup`) once real-world usage and `Now`/`Next` refinements have settled, spawning focused rework sub-plans only for concrete findings.
- **Non-Goals:**
  - Do not execute before `P21`, `P22`, `P25`, and `P29` settle (deferred to `Later` in the Roadmap).
  - Do not edit `skills/*/SKILL.md` directly during the audit pass without confirming findings and scoping follow-up edits.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `docs/skill-review.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-planning/SKILL.md`, `skills/supernature-scope/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-setup/SKILL.md`, `skills/supernature-setup/migration.md`.

## Technical Plan & Constraints

- **Evaluation Protocol (`docs/skill-review.md` SSoT):**
  1. **Qualitative Review (§1):** Mission fit, layer fit, sibling boundaries, and failure-mode justification across all 5 skills.
  2. **Compliance Audit (§2):** Audit every skill against all Hard Pass/Fail Invariants (including **Method Differentiation**, frontmatter/trigger clarity, modularity/coupling, harness portability, convention over config) and soft size targets (`~30–60` lines).
  3. **Empirical Validation (§3):** Incorporate findings from `P21`, `P22`, `P23`, and real downstream usage to prune low-value rules or tighten ambiguous triggers.
  4. **Deterministic Verification (§4):** Run full §4 CLI checks (`wc -lw`, leak/coupling/version/symlink greps, `check_plan_index.py`, `unittest`).
- **Outcome Handling:** Record dispositions (`Pass` / `Revise` / `Merge` / `Drop`) per skill; spawn atomic rework sub-plans (referenced by bare Plan ID) only where concrete gaps are found.
- **Open Design Decisions:** None.

## Implementation Checklist

1. Run the full `docs/skill-review.md` (§1–§4) review and compliance audit across all 5 product skills and `docs/skill-review.md`.
2. Present concrete findings and dispositions per skill to the user and confirm which rework sub-plans to spawn.
3. Create any confirmed rework sub-plans under `.planning/` and update `.planning/README.md` (`## 📋 Open Plans` + `## 🗺️ Roadmap`).
4. Verify `check_plan_index.py` and `unittest`, commit outputs, and archive `P36` into `.planning/archive/<YYYY>-W<NN>/`.

## Verification & Doc-Sync

- Every skill has an explicit disposition (`Pass` / `Revise` / `Merge` / `Drop`) grounded in `docs/skill-review.md` §1–§4.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `.planning/README.md` (and `docs/skill-review.md` / `skills/supernature-setup/migration.md` if any follow-up changes occur).
