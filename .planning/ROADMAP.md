# 🗺️ Project Roadmap

High-level execution horizon for `supernature-skills`. Open Plans are indexed 1:1 in [README.md](./README.md); this roadmap records goals, coarse dependencies, and bare Plan IDs (never relative Plan links).

## 🟢 Now — Skill Polish & Public Release

Goal: finalize skill prose/triggers and publish `supernature-skills` to GitHub.

- **Publish to GitHub (`P18`):** Unblocked (`P17` audit passed, `v0.1` tagged in `P20`). Can ship `v0.1` immediately or right after the `Now` skill refinements below.
- **Method Differentiation Review (`P27`):** Read-only editorial pass over all 5 skills + `docs/skill-review.md` to prevent baking conflated terms (`review` vs. `audit` vs. `verification`) into upcoming edits.
- **Staged Gap Remediation (`P29`):** Refine `supernature-sdlc` and `supernature-baseline` to suggest follow-up plans for audit gaps without `.planning/` coupling.
- **Scope Method Catalog (`P26`):** Curate established outcome-definition and detail-deduction methods with domain-fit trade-offs in `supernature-scope` (coordinate terminology with `P27`).
- **Unified `AGENTS.md` Triggers (`P25`):** Evaluate and specify compact activation triggers across all 5 skills in `supernature-sync` Step 7 (prerequisite for `P22`).

## 🟡 Next — Validation & Repo Self-Adoption

Goal: empirically validate the stabilized 5-skill catalog and finish self-adoption in this repository.

- **Trigger & Boundary Precision Matrix (`P22`):** Depends on `P25` and `P27` settling trigger and terminology wording.
- **End-to-End Lifecycle Walkthrough (`P21`):** Depends on `P25`, `P26`, `P27`, `P29` (and ideally `P18` to exercise the live GitHub bootstrap prompt).
- **SDLC Adoption in `docs/` (`P28`):** Map all 5 SDLC aspects to existing docs with `N/A` rationales and explicit Security gap notice (independent of `P21`/`P22`).
- **`AGENTS.md` §5 Placement (`P30`):** Decide whether to embed `supernature-baseline` §5 standing session-hygiene rules in `AGENTS.md` after `P25` settles the managed block shape.

## 🔵 Later — Portability Spot-Check & v2+ Research

Goal: verify cross-harness/model portability and evaluate deferred v2+ enhancements after real-world usage.

- **Secondary Harness & Sonnet Smoke Check (`P23`):** Depends on `P21` fixture and stabilized skill prose (conserves limited Sonnet tokens).
- **Post-Sync Verification & Commit Convention (`P11`):** Deferred from `supernature-sync` v1; revisit after real downstream sync feedback (`P18` + `P21`).
- **SDLC Doc Manifest & Discovery (`P02`):** Speculative research; lowest priority given the convention-over-config invariant in `docs/skill-review.md`.
