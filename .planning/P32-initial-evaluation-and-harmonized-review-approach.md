# 🧭 P32 — Initial General Evaluation & Harmonized Skill Review Approach (Sub-Plan of `P27`)

## Context

- **Problem:** Before running per-skill reviews and reworks under master Plan `P27`, the catalog lacks a shared, explicit method-differentiation baseline (for example, distinguishing **review**, **audit**, **verification/testing**, **validation**, and **bootstrap**). Without an initial general evaluation, each per-skill rework risks inventing slightly different definitions or missing cross-cutting terminology drift in `docs/skill-review.md`.
- **Scope:**
  - Run a high-level cross-catalog evaluation of `docs/skill-review.md` and all five `skills/*/SKILL.md` files to catalogue recurring method conflations and mode-mixing patterns.
  - Synthesize conclusions into a compact, harmonized **Method-Differentiation Baseline & Per-Skill Review Protocol**.
  - Create and register (a) a dedicated follow-up Plan capturing `P32`'s conclusions (updating `docs/skill-review.md`) and (b) the subsequent per-skill review & rework Plans under `.planning/`.
- **Non-Goals:**
  - Do not edit `docs/skill-review.md` or `skills/*/SKILL.md` directly inside `P32` (all edits execute in the spawned conclusions follow-up Plan and per-skill sub-plans).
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
  2. **Conclusions Follow-Up Plan:** Dedicated Plan capturing `P32`'s conclusions to align `docs/skill-review.md` (Qualitative Review §1, Compliance Audit §2/§4, Empirical Dry Run §3, and Method Differentiation criterion).
  3. **Per-Skill Sub-Plans:** Spawn and register focused per-skill review & rework Plans under `.planning/` referencing the harmonized baseline.
- **Settled Design Decisions:**
  1. **Read-Only Evaluation + Follow-Up Plans:** `P32` does not mutate `docs/skill-review.md` or `skills/` directly; it produces a follow-up Plan with the review conclusions (for `docs/skill-review.md`) plus the per-skill review & rework Plans.
- **Open Design Decisions:**
  1. **Per-Skill Plan Granularity:** Spawn one Plan per skill for all 5 skills (`5` sub-plans) vs. spawn sub-plans only for skills where the initial evaluation finds concrete method-differentiation issues.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (all 5 skills vs. findings-only sub-plans).
2. Perform the read-only cross-catalog evaluation of `docs/skill-review.md` and all five `skills/*/SKILL.md` files, recording recurring method conflations and mode-mixing patterns.
3. Present the evaluation summary, conclusions, and proposed harmonized method-differentiation rubric to the user for confirmation.
4. Create and register (a) the follow-up Plan capturing `P32`'s conclusions (for `docs/skill-review.md`) and (b) the per-skill review & rework Plans under `.planning/`, and sync `.planning/README.md` (`## 🗺️ Roadmap` + `## 📋 Open Plans`).
5. Run `check_plan_index.py` and `unittest`, commit the spawned Plans atomically, then archive `P32` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Cross-catalog evaluation covers `docs/skill-review.md` and all five skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-sync`).
- Harmonized review approach is documented and confirmed before per-skill sub-plans are executed.
- Both the conclusions follow-up Plan and the per-skill sub-plans are registered in `.planning/README.md` with `check_plan_index.py` exiting `0` and `unittest` exiting `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `.planning/README.md` (`## 🗺️ Roadmap` and `## 📋 Open Plans`); `No documentation affected` outside `.planning/` during `P32` (edits to `docs/skill-review.md` happen in the spawned conclusions follow-up Plan).
