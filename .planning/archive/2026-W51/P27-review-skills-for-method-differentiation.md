# 🔬 P27 — Master Plan: Harmonized Method-Differentiation Review & Rework

## Context

- **Problem:** Across the `supernature-*` skill catalog and `docs/skill-review.md`, distinct engineering and evaluation methods are occasionally blurred or conflated (for example: **review** vs. **audit** vs. **verification/testing**, **validation** vs. **verification**, and **bootstrap** vs. **audit**). Reviewing and reworking all five skills ad hoc risks inconsistent terminology across skills.
- **Scope:** Coordinate a structured two-phase review and rework program across `docs/skill-review.md` and all five product skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-sync`):
  - **Phase 1 (`P32` — Initial General Evaluation):** Establish a harmonized method-differentiation rubric and terminology baseline, align `docs/skill-review.md`, and spawn focused per-skill review & rework sub-plans.
  - **Phase 2 (Per-Skill Review & Rework Sub-Plans):** Execute one atomic review-and-rework Plan per skill using the harmonized rubric locked in `P32`.
- **Non-Goals:**
  - Do not edit `skills/*/SKILL.md` or `docs/skill-review.md` directly inside `P27` (all work executes through `P32` and the per-skill sub-plans).
  - Do not bloat `SKILL.md` files into academic glossaries (`docs/skill-review.md` §2 soft size target `~30–60` lines remains binding).
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `docs/skill-review.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-planning/SKILL.md`, `skills/supernature-scope/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-sync/SKILL.md`.

## Technical Plan & Constraints

- **Program Architecture (Two-Phase Harmonized Rollout):**
  1. **Sub-Plan `P32` (Initial General Evaluation & Harmonized Approach):** Perform a cross-catalog scan, lock the shared method taxonomy (`Review` vs. `Audit` vs. `Verification/Testing`, `Validation` vs. `Verification`, `Bootstrap` vs. `Audit`, `Framing` vs. `Decomposition`), update `docs/skill-review.md` as the harmonized baseline, and create the per-skill review & rework sub-plans.
  2. **Subsequent Per-Skill & Conclusions Sub-Plans (Spawned by `P32`):**
     - `P33` — Codify the harmonized 5-method taxonomy in `docs/skill-review.md` (`Review`, `Audit`, `Verification/Testing`, `Validation`, `Bootstrap vs. Maintenance`).
     - `P34` — Rework `supernature-sdlc` for Bootstrap/Audit/Maintenance, Verification vs. Code Review, and Security audit differentiation.
     - `P35` — Rework `supernature-baseline` to separate explicit Audit mode from Bootstrap and sharpen §5 verification wording.
     - (`supernature-planning`, `supernature-scope`, and `supernature-sync` passed initial evaluation with no rework sub-plans needed.)
- **Constraints:**
  - Keep every sub-plan atomic, stateless, and independently verifiable.
  - Reference sub-plans by bare Plan IDs (e.g., `` `P32` ``) rather than relative links that break on archival.
- **Open Design Decisions:** None (delegated to `P32` and each per-skill sub-plan).

## Implementation Checklist

1. Execute `P32` (initial general evaluation, harmonized review approach, and spawning `P33`–`P35`) — completed.
2. Execute and archive `P33` (codify 5-method taxonomy in `docs/skill-review.md`), then `P34` (`supernature-sdlc` rework) and `P35` (`supernature-baseline` rework).
3. Run a final catalog-wide verification pass (`docs/skill-review.md` §4 checks + `check_plan_index.py` + `unittest`) confirming harmonized terminology across all five skills and `docs/skill-review.md`.
4. Archive `P27` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `P32` and all spawned per-skill review & rework sub-plans are completed and archived.
- All `docs/skill-review.md` §4 deterministic checks pass (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`).
- `git status --short` is empty after commits.
- Doc-Sync targets: handled within `P32` (`docs/skill-review.md`) and each per-skill sub-plan (`skills/*/SKILL.md`, `skills/supernature-sync/migration.md`, `README.md`).
