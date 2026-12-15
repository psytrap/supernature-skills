# 🧭 P04 — Add Progressive Method Catalog to Skill

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Add an on-demand progressive reference `skills/from-scratch/references/methods.md` (`<= 75` lines, cap `90`) providing a concise, trade-off-driven catalog of software engineering methods across the four adaptive lifecycle axes of `from-scratch`, wire it progressively into [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) and `references/{initiate,iterate}.md`, and sync [README.md](../README.md) + [docs/design-and-validation.md](../docs/design-and-validation.md).
- **Cut-Line (Out of Scope):** Never dump the full catalog onto users or mandate any single method; exclude vague corporate buzzwords or heavyweight enterprise frameworks; keep `methods.md` strictly unloaded during normal single-file or already-decided coding iterations.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Selection Rule at Top of `references/methods.md`:** Propose `1` lightweight default stack directly for small/crisp scopes; present `2–3` context-matched candidates with trade-offs for complex or high-uncertainty scopes, and confirm with the human before applying.
- **Four Compact Tables (`Method | Best For | Core Output / Mechanic | Trade-Off`):**
  1. **Problem & Boundary Framing:** `Problem-Outcome Brief`, `Intent / RFC Summary`, `Shape Up Pitch (Appetite & No-Gos)`, `Jobs-to-be-Done (JTBD)`, `Working Backwards (PR/FAQ)`.
  2. **Work Decomposition & Increment Strategies:** `Foundational Core / Layer-First`, `Contract / Interface-First`, `Component / Milestone Phasing`, `Risk-First Assumption Spike`, `Seam / Strangler Migration`, and `Vertical Slicing / Walking Skeleton` (`SPIDR`, `User Story Mapping`), plus `Example Mapping` and `State / Event Modeling`.
  3. **Architecture, Testing & Pre-Release Staging:** `Inline Architecture Map` vs. `ADRs`; `Property / Invariant Testing`, `Golden-Fixture / Contract Suites`, `Clean-Room Artifact Smoke`, `Local Runtime Parity`, `Ephemeral Preview / Shared Staging / Canary / Hardware-Bench Gate`.
  4. **Iteration & Plan Tracking:** `Inline / Ephemeral`, `Single Rolling PLAN.md`, `Structured .planning/ Directory` (stateless `P<NN>-<slug>.md`, `1:1` `.planning/README.md` with workflow-aligned outline, optional `archive/`, optional `## Roadmap`), `External Issue Tracker + Repo ADRs`.
- **Progressive Wiring & Sibling-Plan Compatibility (`P02`, `P03`):**
  - Link `[references/methods.md](./references/methods.md)` in `SKILL.md` Layer 2 as an on-demand reference (satisfying `verify_skill.py`'s `1:1` `SKILL.md <-> references/*.md` orphan check).
  - Link `[methods.md](./methods.md)` from `initiate.md` Stage 2 (and `iterate.md` Step 1 when decomposing broad ambiguous increments), keeping all links strictly inside `skills/from-scratch/` (`P03`-compatible) and preserving `.planning/` first-class mechanics (`P02`-compatible).
- **Trade-Off:** Concentrating concrete method comparisons in an on-demand `references/methods.md` keeps `SKILL.md` (`~32` lines) and `initiate.md` (`~40` lines) lean while giving agents concrete, high-signal trade-offs whenever method selection is actually needed.

## 📋 3. Ordered Atomic Steps

1. Create `skills/from-scratch/references/methods.md` (`<= 75` lines, cap `90`) with the selection rule and four concise trade-off tables.
2. Add the on-demand `[references/methods.md](./references/methods.md)` routing bullet to [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) Layer 2, and reference `[methods.md](./methods.md)` in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) Stage 2 (and [iterate.md](../skills/from-scratch/references/iterate.md) Step 1).
3. Sync [README.md](../README.md) (`Architecture` & `Repository Layout`) and [docs/design-and-validation.md](../docs/design-and-validation.md) (`Progressive Context Budgets` list of `references/*.md` files; update `README.md` non-goal wording if needed so it distinguishes bloated ceremony from the concise trade-off catalog).
4. Close `P04`: delete `.planning/P04-add-method-catalog.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; confirms `methods.md <= 90` lines, linked from `SKILL.md`, zero leaks, intra-payload links valid, all unit tests pass)
  - `wc -l skills/from-scratch/SKILL.md skills/from-scratch/references/*.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), `skills/from-scratch/references/{initiate,iterate,methods}.md`, [README.md](../README.md), [docs/design-and-validation.md](../docs/design-and-validation.md), [.planning/README.md](./README.md).
