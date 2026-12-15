# 🧭 P02 — Add Iteration-Based Plan Outline to `.planning/README.md`

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Add a concise, flexible plan outline to [.planning/README.md](./README.md) grounded directly in the iteration workflow ([skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md)), and note in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) (`Structured .planning/ Directory`) that `.planning/README.md` summarizes an iteration-aligned plan outline above the flat `1:1` open-plan table.
- **Cut-Line (Out of Scope):** Do **not** lock plans into rigid literal `##` heading strings or add section-heading regex checks to [scripts/verify_skill.py](../scripts/verify_skill.py); do not add `.planning/archive/` or `## Roadmap`.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Workflow-Driven Outline (Not Fixed Heading Strings):** Guide each stateless `P<NN>-<slug>.md` plan in `.planning/README.md` (`~6–8` lines above the table, linking [iterate.md](../skills/from-scratch/references/iterate.md) as SSoT) to cover the four stages of the iteration loop proportionally using natural headings fit for the slice:
  1. **Frame (`iterate.md` Step 1):** Behavioral outcome and explicit cut-line / non-goals.
  2. **Inspect & Design (`iterate.md` Step 2):** Real target files/interfaces, preserved invariants, risks, and trade-offs (pausing at the human approval gate before execution).
  3. **Build & Verify (`iterate.md` Step 3):** Ordered atomic steps grounded in failing-first tests/reproducers and narrow per-step checks.
  4. **Sync & Close (`iterate.md` Step 4):** Full multi-tier/pre-release checks, enduring docs/contracts to sync, and deleting the plan + table row on close.
- **Skill Sync (`initiate.md`):** Add one short clause noting `.planning/README.md` pairs a brief workflow-aligned plan outline ([iterate.md](./iterate.md)) with the flat `1:1` open-plan table (`0` net lines added; intra-payload link `./iterate.md` stays self-contained inside `skills/from-scratch/`).
- **Trade-Off:** Linking `iterate.md` and stating required *concerns* rather than rigid heading strings prevents template ceremony and heading-regex failures while ensuring every plan covers framing, design, atomic test-grounded execution, and truth sync.

## 📋 3. Ordered Atomic Steps

1. Update [.planning/README.md](./README.md) to add the compact iteration-based plan outline above the open-plans table (using code spans for `P<NN>-<slug>.md` so `1:1` link parity stays clean).
2. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) (`Structured .planning/ Directory` bullet) to reference pairing a brief workflow-aligned outline ([iterate.md](./iterate.md)) with the flat `1:1` table in `.planning/README.md`.
3. Verify [docs/design-and-validation.md](../docs/design-and-validation.md) and [README.md](../README.md) need no further edits (`verify_skill.py` checks remain unchanged).
4. Close `P02`: delete `.planning/P02-specify-plan-outline.md`, remove its row from [.planning/README.md](./README.md) (preserving other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`, `7/7` tests pass)
  - `wc -l .planning/README.md skills/from-scratch/references/initiate.md` (within progressive budgets)
- **Truth-Sync Targets:** [.planning/README.md](./README.md), [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md).
