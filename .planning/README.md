# 📋 Planning

## 🗺️ Roadmap

High-level execution horizon for `supernature-skills` (goals, coarse dependencies, and bare Plan IDs).

### 🟢 Now — Skill Polish & Public Release

Goal: finalize skill prose/triggers and publish `supernature-skills` to GitHub.

- **Publish to GitHub (`P18`):** Unblocked (`P17` audit passed, `v0.1` tagged in `P20`). Can ship `v0.1` immediately or right after the `Now` skill refinements below.
- **Harmonized Method-Differentiation Review (`P27` -> `P33`, `P34`, `P35`):** Master review program (`P27`); `P32` evaluation completed and spawned `P33` (codify 5-method taxonomy in `docs/skill-review.md`), `P34` (`supernature-sdlc` rework), and `P35` (`supernature-baseline` rework).
- **Staged Gap Remediation (`P29`):** Refine `supernature-sdlc` and `supernature-baseline` to suggest follow-up plans for audit gaps without `.planning/` coupling.
- **Unified `AGENTS.md` Triggers (`P25`):** Evaluate and specify compact activation triggers across all 5 skills in `supernature-sync` Step 7 (prerequisite for `P22`).

### 🟡 Next — Validation & Repo Self-Adoption

Goal: empirically validate the stabilized 5-skill catalog and finish self-adoption in this repository.

- **Trigger & Boundary Precision Matrix (`P22`):** Depends on `P25` and `P27` settling trigger and terminology wording.
- **End-to-End Lifecycle Walkthrough (`P21`):** Depends on `P25`, `P27`, `P29` (and ideally `P18` to exercise the live GitHub bootstrap prompt).
- **SDLC Adoption in `docs/` (`P28`):** Map all 5 SDLC aspects to existing docs with `N/A` rationales and explicit Security gap notice (independent of `P21`/`P22`).
- **`AGENTS.md` §5 Placement (`P30`):** Decide whether to embed `supernature-baseline` §5 standing session-hygiene rules in `AGENTS.md` after `P25` settles the managed block shape.

### 🔵 Later — Portability Spot-Check & v2+ Research

Goal: verify cross-harness/model portability and evaluate deferred v2+ enhancements after real-world usage.

- **Secondary Harness & Sonnet Smoke Check (`P23`):** Depends on `P21` fixture and stabilized skill prose (conserves limited Sonnet tokens).
- **Post-Sync Verification & Commit Convention (`P11`):** Deferred from `supernature-sync` v1; revisit after real downstream sync feedback (`P18` + `P21`).
- **SDLC Doc Manifest & Discovery (`P02`):** Speculative research; lowest priority given the convention-over-config invariant in `docs/skill-review.md`.

## 📋 Open Plans

Open project Plans under `.planning/`. Completed Plans are moved to `.planning/archive/<YYYY>-W<NN>/` and removed from this index.

| Plan | Summary |
| :--- | :--- |
| [P02](./P02-evaluate-sdlc-doc-manifest.md) | Evaluate project-level SDLC documentation manifests, discovery mechanisms, and alignment with standard repository documentation conventions. |
| [P11](./P11-define-sync-verification-and-commit-convention.md) | Define the post-sync verification and commit convention for a later version of `supernature-sync` (deferred from the first version). |
| [P18](./P18-publish-to-github.md) | Create/configure the `psytrap/supernature-skills` GitHub remote, finalize `README.md`, optionally cut an initial `vX.Y` release, and push `main` after `P17` passes. |
| [P21](./P21-lifecycle-walkthrough-skill-testing.md) | Run an end-to-end synthetic project lifecycle walkthrough exercising all four `supernature-*` skills (install, baseline, SDLC, planning, drift/migration update) to surface defects and friction. |
| [P22](./P22-trigger-and-boundary-precision-testing.md) | Run a near-miss and false-positive prompt matrix across all four `supernature-*` skills to verify trigger precision and sibling boundaries. |
| [P23](./P23-secondary-harness-and-sonnet-smoke-check.md) | Run a token-frugal 2-prompt portability smoke check (plan-first stop gate + sync drift gate) on Claude Sonnet and/or a secondary harness. |
| [P25](./P25-evaluate-unified-skill-activation-triggers.md) | Evaluate and specify unified, compact `AGENTS.md` activation triggers across all `supernature-*` skills inside the `supernature-sync` managed block. |
| [P27](./P27-review-skills-for-method-differentiation.md) | Master plan coordinating a harmonized method-differentiation review & rework across `docs/skill-review.md` and all five `supernature-*` skills (Phase 1: `P32`; Phase 2: per-skill sub-plans). |
| [P28](./P28-adopt-supernature-sdlc-in-docs.md) | Adopt `supernature-sdlc` in `docs/` (5-aspect SSoT mapping, explicit `N/A` rationales, and explicit Security gap notice). |
| [P29](./P29-refine-sdlc-suggest-plans-for-missing-docs.md) | Refine `supernature-sdlc` and `supernature-baseline` to suggest creating follow-up plans (generically, without `.planning/` coupling) when audits uncover missing docs or contract gaps. |
| [P30](./P30-decide-baseline-section5-placement-in-agents-md.md) | Decide whether to embed `supernature-baseline` §5 standing session-hygiene rules in `AGENTS.md` or keep them in user-global rules only (deferred from `P12`). |
| [P32](./P32-initial-evaluation-and-harmonized-review-approach.md) | Sub-plan of `P27`: run initial general evaluation across `docs/skill-review.md` and all five skills, then create a conclusions follow-up Plan and per-skill review & rework Plans. |
| [P33](./P33-harmonize-method-taxonomy-in-skill-review.md) | Sub-plan of `P27` (from `P32` conclusions): codify the harmonized 5-method taxonomy in `docs/skill-review.md` and add the Method Differentiation criterion. |
| [P34](./P34-rework-supernature-sdlc-method-differentiation.md) | Sub-plan of `P27` (after `P33`): rework `supernature-sdlc` for Bootstrap/Audit/Maintenance, Verification vs. Code Review, and Security audit differentiation. |
| [P35](./P35-rework-supernature-baseline-method-differentiation.md) | Sub-plan of `P27` (after `P33`): rework `supernature-baseline` to separate explicit Audit mode from Bootstrap and sharpen §5 verification wording. |
