# 📋 Planning

## 🗺️ Roadmap

High-level execution horizon for `supernature-skills` (goals, coarse dependencies, and bare Plan IDs).

### 🟢 Now — Skill Polish & Public Release

Goal: finalize skill prose/triggers and publish `supernature-skills` to GitHub.

- **Publish to GitHub (`P18`):** Unblocked (`P17` audit passed, `v0.1` tagged in `P20`). Can ship `v0.1` immediately or right after the `Now` skill refinements below.
- **Staged Gap Remediation (`P29`):** Refine `supernature-sdlc` and `supernature-baseline` to suggest follow-up plans for audit gaps without `.planning/` coupling.
- **Self-Contained Managed Block (`P40`):** Move the `## 🔗 Supernature Skills` heading inside the managed markers and emit generic baseline invariants + session hygiene from `supernature-baseline`.

### 🟡 Next — Validation & Repo Self-Adoption

Goal: empirically validate the stabilized 5-skill catalog and finish self-adoption in this repository.

- **Trigger & Boundary Precision Matrix (`P22`):** Unblocked (`P25` and `P27` completed).
- **End-to-End Lifecycle Walkthrough (`P21`):** Depends on `P29` (`P25`, `P27` completed; ideally after `P18` to exercise the live GitHub bootstrap prompt).
- **SDLC Adoption in `docs/` (`P28`):** Map all 5 SDLC aspects to existing docs with `N/A` rationales and explicit Security gap notice (independent of `P21`/`P22`).

### 🔵 Later — Portability Spot-Check & v2+ Research

Goal: verify cross-harness/model portability and evaluate deferred v2+ enhancements after real-world usage.

- **Secondary Harness & Sonnet Smoke Check (`P23`):** Depends on `P21` fixture and stabilized skill prose (conserves limited Sonnet tokens).
- **Catalog Skill Review — Round 2 (`P36`):** Periodic full-catalog qualitative review and compliance audit against `docs/skill-review.md` (all 5 methods) after `P18`, `P21`, `P22`, `P25`, and `P29` settle.
- **Post-Sync Verification & Commit Convention (`P11`):** Deferred from `supernature-setup` v1; revisit after real downstream sync feedback (`P18` + `P21`).
- **Re-Evaluate Canonical Commands in `AGENTS.md` (`P39`):** Decide after `P21`/real usage whether `AGENTS.md` needs a `Canonical commands` pointer or `supernature-baseline` Part 1 should make it optional.
- **SDLC Doc Manifest & Discovery (`P02`):** Speculative research; lowest priority given the convention-over-config invariant in `docs/skill-review.md`.

## 📋 Open Plans

Open project Plans under `.planning/`. Completed Plans are moved to `.planning/archive/<YYYY>-W<NN>/` and removed from this index.

| Plan | Summary |
| :--- | :--- |
| [P02](./P02-evaluate-sdlc-doc-manifest.md) | Evaluate project-level SDLC documentation manifests, discovery mechanisms, and alignment with standard repository documentation conventions. |
| [P11](./P11-define-sync-verification-and-commit-convention.md) | Define the post-sync verification and commit convention for a later version of `supernature-setup` (deferred from the first version). |
| [P18](./P18-publish-to-github.md) | Create/configure the `psytrap/supernature-skills` GitHub remote, finalize `README.md`, optionally cut an initial `vX.Y` release, and push `main` after `P17` passes. |
| [P21](./P21-lifecycle-walkthrough-skill-testing.md) | Run an end-to-end synthetic project lifecycle walkthrough exercising all four `supernature-*` skills (install, baseline, SDLC, planning, drift/migration update) to surface defects and friction. |
| [P22](./P22-trigger-and-boundary-precision-testing.md) | Run a near-miss and false-positive prompt matrix across all four `supernature-*` skills to verify trigger precision and sibling boundaries. |
| [P23](./P23-secondary-harness-and-sonnet-smoke-check.md) | Run a token-frugal 2-prompt portability smoke check (plan-first stop gate + sync drift gate) on Claude Sonnet and/or a secondary harness. |
| [P28](./P28-adopt-supernature-sdlc-in-docs.md) | Adopt `supernature-sdlc` in `docs/` (5-aspect SSoT mapping, explicit `N/A` rationales, and explicit Security gap notice). |
| [P29](./P29-refine-sdlc-suggest-plans-for-missing-docs.md) | Refine `supernature-sdlc` and `supernature-baseline` to suggest creating follow-up plans (generically, without `.planning/` coupling) when audits uncover missing docs or contract gaps. |
| [P36](./P36-catalog-skill-review-round-2.md) | Deferred Round 2 periodic full-catalog review and compliance audit across all five `supernature-*` skills against `docs/skill-review.md` after real-world usage and `Now`/`Next` refinements. |
| [P39](./P39-reevaluate-canonical-commands-in-agents-md.md) | Deferred re-evaluation of whether `AGENTS.md` needs a `Canonical commands` line or `supernature-baseline` Part 1 should make it optional. |
| [P40](./P40-self-contained-managed-block-and-generic-baseline-invariants.md) | Make the managed `AGENTS.md` block self-contained (`## 🔗 Supernature Skills` inside markers) and emit generic baseline invariants + session hygiene from `supernature-baseline`. |
