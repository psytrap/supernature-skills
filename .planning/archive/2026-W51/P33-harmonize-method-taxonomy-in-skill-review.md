# 🛡️ P33 — Codify Harmonized 5-Method Taxonomy in `docs/skill-review.md` (Sub-Plan of `P27`)

## Context

- **Problem:** Initial evaluation (`P32`) found that [docs/skill-review.md](../docs/skill-review.md) labels all four evaluation activities under one "Skill Review" umbrella while mixing **Qualitative Review** (§1), **Compliance Audit** (§2 Hard Invariants), **Empirical Validation** (§3 Dry Run), and **Deterministic Verification** (§4 Shell Checks), and lacks an explicit **Method Differentiation** criterion for skills.
- **Scope:** Update `docs/skill-review.md` to codify the harmonized 5-method taxonomy agreed in `P32` (**Review**, **Audit**, **Verification/Testing**, **Validation**, **Bootstrap vs. Maintenance**), clarify section labels (§1–§4) accordingly, and add a compact **Method Differentiation** quality criterion so subsequent per-skill reworks (`P34`, `P35`) reference one SSoT.
- **Non-Goals:**
  - Do not edit `skills/*/SKILL.md` in this Plan (per-skill reworks execute in `P34` and `P35`).
  - Do not turn `docs/skill-review.md` into a verbose glossary (keep additions compact and scannable).
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `docs/skill-review.md` (§1–§5), `README.md` (line 24 doc summary).

## Technical Plan & Constraints

- **Settled 5-Method Taxonomy (From `P32`):**
  1. **Review (Qualitative Critique):** Human/peer judgment on design clarity, mission fit, trade-offs, and proportional scope.
  2. **Audit (Compliance Check):** Systematic inspection of existing artifacts against an explicit contract, invariant table, or checklist (pass/fail gap findings).
  3. **Verification / Testing (Deterministic Execution):** Repeatable automated commands, scripts, or test suites proving specification/invariant compliance.
  4. **Validation (Goal/Problem Fit):** Confirming the right problem/outcome is targeted (including empirical Baseline-vs-Skill dry runs).
  5. **Bootstrap / Authoring vs. Maintenance / Sync:** Creating greenfield contracts/docs vs. auditing or updating existing ones.
- **Target Updates in `docs/skill-review.md`:**
  - Clarify §1 (`Qualitative Review`), §2 (`Compliance Audit Criteria` — adding **Method Differentiation** so skills do not conflate review, audit, verification, validation, or bootstrap vs. maintenance), §3 (`Empirical Validation: Baseline-vs-Skill Dry Run`), and §4 (`Deterministic Verification Checks`).
- **Open Design Decisions:** None.

## Implementation Checklist

1. Update `docs/skill-review.md` to codify the compact 5-method taxonomy, align §1–§4 headings/labels, and add the **Method Differentiation** criterion under §2.
2. Doc-Sync `README.md` if the `docs/skill-review.md` description needs adjustment (or record `No documentation affected` with rationale).
3. Run all `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, leak/coupling/symlink greps) and commit implementation + Doc-Sync atomically (`docs(review): codify 5-method taxonomy in skill-review.md (P33)`).
4. Archive `P33` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `docs/skill-review.md` explicitly distinguishes Review (§1), Compliance Audit (§2), Empirical Validation (§3), and Deterministic Verification (§4), and includes the Method Differentiation criterion.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `docs/skill-review.md`, `README.md` (if affected).
