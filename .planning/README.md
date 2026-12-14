# 📋 Planning Index

Open project Plans under `.planning/`. Completed Plans are moved to `.planning/archive/<YYYY>-W<NN>/` and removed from this index. See [ROADMAP.md](./ROADMAP.md) for high-level sequencing and horizons.

| Plan | Summary |
| :--- | :--- |
| [P02](./P02-evaluate-sdlc-doc-manifest.md) | Evaluate project-level SDLC documentation manifests, discovery mechanisms, and alignment with standard repository documentation conventions. |
| [P11](./P11-define-sync-verification-and-commit-convention.md) | Define the post-sync verification and commit convention for a later version of `supernature-sync` (deferred from the first version). |
| [P18](./P18-publish-to-github.md) | Create/configure the `psytrap/supernature-skills` GitHub remote, finalize `README.md`, optionally cut an initial `vX.Y` release, and push `main` after `P17` passes. |
| [P21](./P21-lifecycle-walkthrough-skill-testing.md) | Run an end-to-end synthetic project lifecycle walkthrough exercising all four `supernature-*` skills (install, baseline, SDLC, planning, drift/migration update) to surface defects and friction. |
| [P22](./P22-trigger-and-boundary-precision-testing.md) | Run a near-miss and false-positive prompt matrix across all four `supernature-*` skills to verify trigger precision and sibling boundaries. |
| [P23](./P23-secondary-harness-and-sonnet-smoke-check.md) | Run a token-frugal 2-prompt portability smoke check (plan-first stop gate + sync drift gate) on Claude Sonnet and/or a secondary harness. |
| [P25](./P25-evaluate-unified-skill-activation-triggers.md) | Evaluate and specify unified, compact `AGENTS.md` activation triggers across all `supernature-*` skills inside the `supernature-sync` managed block. |
| [P26](./P26-add-method-catalog-to-supernature-scope.md) | Refactor `supernature-scope` into a two-round workflow (Idea Interview -> Informed Method Selection & Scope Elaboration), curate established methods, and evaluate Double Diamond fit. |
| [P27](./P27-review-skills-for-method-differentiation.md) | Review all five `supernature-*` skills and `docs/skill-review.md` for method differentiation (e.g., review vs. audit vs. verification) and open follow-up Plans for findings. |
| [P28](./P28-adopt-supernature-sdlc-in-docs.md) | Adopt `supernature-sdlc` in `docs/` (5-aspect SSoT mapping, explicit `N/A` rationales, and explicit Security gap notice). |
| [P29](./P29-refine-sdlc-suggest-plans-for-missing-docs.md) | Refine `supernature-sdlc` and `supernature-baseline` to suggest creating follow-up plans (generically, without `.planning/` coupling) when audits uncover missing docs or contract gaps. |
| [P30](./P30-decide-baseline-section5-placement-in-agents-md.md) | Decide whether to embed `supernature-baseline` §5 standing session-hygiene rules in `AGENTS.md` or keep them in user-global rules only (deferred from `P12`). |
| [P31](./P31-embed-roadmap-top-section-in-planning-readme.md) | Move optional roadmapping from a separate `.planning/ROADMAP.md` into a top `## 🗺️ Roadmap` section inside `.planning/README.md` and update `supernature-planning` + tests + docs. |
