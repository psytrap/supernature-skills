# 🧭 P32 — Initial General Evaluation & Harmonized Skill Review Approach (Sub-Plan of `P27`)

## Context

- **Problem:** Before running per-skill reviews and reworks under master Plan `P27`, the catalog lacks a shared, explicit method-differentiation baseline (for example, distinguishing **review**, **audit**, **verification/testing**, **validation**, and **bootstrap**). Without an initial general evaluation, each per-skill rework risks inventing slightly different definitions or missing cross-cutting terminology drift in `docs/skill-review.md`.
- **Scope:**
  - Run a high-level cross-catalog evaluation of `docs/skill-review.md` and all five `skills/*/SKILL.md` files to catalogue recurring method conflations and mode-mixing patterns.
  - Define a compact, harmonized **Method-Differentiation Baseline & Per-Skill Review Protocol** (and align `docs/skill-review.md` once confirmed by the user).
  - Create and register the subsequent per-skill review & rework Plans under `.planning/` so each skill is reviewed and reworked consistently against the same baseline.
- **Non-Goals:**
  - Do not rework `skills/*/SKILL.md` files directly inside `P32` (each skill's rework happens in its own spawned sub-plan).
  - Do not turn `docs/skill-review.md` into a verbose glossary (keep additions compact and scannable).
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `docs/skill-review.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-planning/SKILL.md`, `skills/supernature-scope/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-sync/SKILL.md`, `.planning/P27-review-skills-for-method-differentiation.md`.

## Technical Plan & Constraints

- **Core Method Distinctions to Evaluate & Harmonize:**
  - **Review** (qualitative critique of design, clarity, trade-offs, and mission fit) vs. **Audit** (systematic compliance check against explicit contracts/invariants) vs. **Verification / Testing** (deterministic execution of automated assertions/checks).
  - **Validation** (confirming the right goal/problem is targeted) vs. **Verification** (confirming an artifact meets its contract/spec).
  - **Bootstrap / Authoring** (greenfield creation) vs. **Audit / Update** (evaluating or updating existing artifacts).
  - **Framing / Elicitation** (surfacing goals, constraints, non-goals) vs. **Decomposition / Slicing** (deducing concrete behaviors and ordered increments).
- **Outputs of `P32`:**
  1. **Cross-Catalog Evaluation Summary:** Compact matrix of recurring method conflations across `docs/skill-review.md` and all five skills.
  2. **Harmonized Review Approach (`docs/skill-review.md`):** Align section labels and criteria in `docs/skill-review.md` (distinguishing Qualitative Review §1, Compliance Audit §2/§4, Empirical Dry Run §3, and Method Differentiation criterion) after user confirmation.
  3. **Per-Skill Sub-Plans:** Spawn and register focused per-skill review & rework Plans under `.planning/` referencing the harmonized baseline.
- **Open Design Decisions:**
  1. **Per-Skill Plan Granularity:** Spawn one Plan per skill for all 5 skills (`5` sub-plans) vs. spawn sub-plans only for skills where the initial evaluation finds concrete method-differentiation issues.
  2. **`docs/skill-review.md` Update Timing:** Update `docs/skill-review.md` directly inside `P32` (after confirming findings) vs. track the `docs/skill-review.md` rework as its own sub-plan alongside the skills.

## Implementation Checklist

1. Resolve Open Design Decisions 1–2 with the user.
2. Perform the read-only cross-catalog evaluation of `docs/skill-review.md` and all five `skills/*/SKILL.md` files, recording recurring method conflations and mode-mixing patterns.
3. Present the evaluation summary and proposed harmonized method-differentiation rubric/checklist to the user for confirmation.
4. Apply confirmed updates to `docs/skill-review.md` (if in-scope per Decision 2) so the harmonized review approach is codified as SSoT.
5. Create and register the subsequent per-skill review & rework Plans under `.planning/` (and sync `.planning/README.md` `## 🗺️ Roadmap` + `## 📋 Open Plans`).
6. Run `check_plan_index.py` and `unittest`, commit changes atomically, then archive `P32` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Cross-catalog evaluation covers `docs/skill-review.md` and all five skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-sync`).
- Harmonized review approach is documented and confirmed before per-skill sub-plans are executed.
- All spawned per-skill sub-plans are registered in `.planning/README.md` with `check_plan_index.py` exiting `0` and `unittest` exiting `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `docs/skill-review.md` (per Decision 2), `.planning/README.md` (`## 🗺️ Roadmap` and `## 📋 Open Plans`).
