# 🧭 P06 — Replace Vertical-Slicing Dogma With Method-Agnostic Work Breakdown & Deferral

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Remove hardcoded Agile/XP `"vertical slices"`, `"walking skeleton"`, and anti-horizontal methodology assumptions across `skills/from-scratch/{SKILL.md,references/initiate.md,references/iterate.md,references/align.md}` (and [README.md](../README.md)), replacing them with the true method-agnostic AI-agent constraint (**bounded, independently verifiable increments**), a `1`-sentence agent-constraint rationale in `initiate.md` Stage 3, adaptive decomposition choice (vertical, bottom-up core/layer-first, contract-first, component/milestone phasing, risk spike, or seam migration), and an explicit option to **defer initial work breakdown** to iterative development.
- **Cut-Line (Out of Scope):** Never privilege vertical slicing over foundational/layered, contract-first, or component decomposition; do not add extra mandatory interview stages.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Invariant vs. Methodology Separation:**
  - *AI-Agent Invariant:* Agents degrade and compound errors on large, unbounded changes that exceed reliable context or lack step-by-step deterministic verification — so work must move in **bounded, independently verifiable increments**.
  - *Pluggable Methodology:* **How** work is partitioned (bottom-up core/kernel/data layer first, interface/contract-first, component/milestone phases, risk/feasibility spikes, strangler/migration seams, or end-to-end vertical slices) depends on project domain and user preference — or can be **deferred entirely** at bootstrap.
- **Files Cleaned by `P06`:**
  - [initiate.md](../skills/from-scratch/references/initiate.md) Stage 3 (`Lean Anchor Bootstrap & Optional Initial Work Breakdown`): Explain in `1` sentence *why* bounded increments help coding agents (context focus + step-level verification), then let the human choose **deferring breakdown** vs. **decomposing `1–5` initial increments using a project-appropriate strategy** (referencing `methods.md` once `P04` lands).
  - [iterate.md](../skills/from-scratch/references/iterate.md), [align.md](../skills/from-scratch/references/align.md), [SKILL.md](../skills/from-scratch/SKILL.md) (+ `1:1` shim if frontmatter changes), and [README.md](../README.md): Replace `"vertical slice"` / `"walking skeleton"` mandates with method-neutral **`bounded, verifiable increment`**.
- **Trade-Off:** Preserves context-bounded, step-verifiable execution for AI agents while supporting compilers, protocol kernels, libraries, migrations, and layered systems where forced vertical slicing is counterproductive.

## 📋 3. Ordered Atomic Steps

1. Update [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (and `1:1` [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) shim) to replace `"development slice"` with method-neutral `"development increment"`.
2. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) Stage 3 to remove vertical-slicing/walking-skeleton mandates, state the `1`-sentence context/verification rationale for bounded increments, and offer **project-matched initial breakdown vs. deferring breakdown to iteration**.
3. Update [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) (`Step 1`) and [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md) (`Step 3`) to use method-neutral `"bounded, verifiable increment"` wording, and sync [README.md](../README.md).
4. Close `P06`: delete `.planning/P06-method-agnostic-work-breakdown-and-deferral.md`, remove its row from [.planning/README.md](./README.md), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`, `1:1` shim parity, all budgets `<= 75`/`90`/`100`, all unit tests pass)
  - `grep -rn 'vertical' skills/ .agents/ README.md` (confirm `vertical` appears **only** inside `references/methods.md` as one optional catalog entry once `P04` lands, and **zero** times as a mandate in `SKILL.md`, `initiate.md`, `iterate.md`, `align.md`, or `README.md`)
- **Truth-Sync Targets:** `skills/from-scratch/{SKILL.md,references/initiate.md,references/iterate.md,references/align.md}`, [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md), [README.md](../README.md), [.planning/README.md](./README.md).
