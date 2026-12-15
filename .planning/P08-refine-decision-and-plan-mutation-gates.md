# 🧭 P08 — Refine Decision, Critique & Plan-Mutation Gates

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Close the three gate loopholes exposed by commit `4c53c29` across [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md), and [AGENTS.md](../AGENTS.md) (coordinated with `P01`) so an agent never treats a critique or question as permission to mutate files or plans or silently expand an existing plan's scope.
- **Cut-Line (Out of Scope):** Keep rules method-agnostic (applying equally to `.planning/`, `PLAN.md`, external issue trackers, and inline plans) with zero bloated legalese (`<= +3` lines total across `SKILL.md` and `iterate.md`).

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Root-Cause Loopholes Closed:**
  1. **Critique / Question != Edit Authorization ([SKILL.md](../skills/from-scratch/SKILL.md) Invariant 3 — `Human Decision Gates`):** Explicitly distinguish *observations, critiques, and questions* from *action directives*. When a user critiques an artifact, flags a policy violation, or asks a design question without explicitly requesting edits, respond strictly read-only: confirm diagnosis, present concrete options/trade-offs, and pause — **never** mutate code, docs, or plan/tracker artifacts or create commits on an unapproved critique turn.
  2. **Plan-Mutation & Scope-Lock Gate ([iterate.md](../skills/from-scratch/references/iterate.md) Step 2 — `Hard Stop Gate`):** Extend the stop gate beyond code implementation to **plan/tracker artifacts themselves**: create, rename, or revise plans/tickets only on an explicit human request (`create plan`, `update P<NN>`), and never silently fold a newly discovered cross-cutting refactor into an existing narrow plan or mutate sibling plans without confirmation.
  3. **Repository Self-Enforcement ([AGENTS.md](../AGENTS.md), coordinated with `P01`):** Encode the exact `Critique != Mutation` and `No Unapproved Plan Scope Expansion` rules in root `AGENTS.md` so every turn in this repository enforces them unconditionally.
- **Trade-Off:** Adds one short pause turn whenever a user raises an open critique without naming an action, preventing unwanted multi-file commits, silent plan scope creep, and git history churn.

## 📋 3. Ordered Atomic Steps

1. Tighten Layer-1 Invariant 3 (`Human Decision Gates`) in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (`<= +1` line) to state that critiques, defect reports, and questions are read-only until the human issues an explicit directive to plan, revise, or execute.
2. Tighten `Hard Stop Gate` in [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) Step 2 (`<= +2` lines) to forbid unrequested plan/ticket rewrites, silent scope expansion of existing plans, and unapproved sibling-plan edits.
3. Sync [AGENTS.md](../AGENTS.md) (`Iteration Workflow` / `Iteration Discipline`, coordinated with `P01`) and check [README.md](../README.md) / [docs/design-and-validation.md](../docs/design-and-validation.md) for truth sync.
4. Close `P08`: delete `.planning/P08-refine-decision-and-plan-mutation-gates.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; all line budgets `<= 75`/`90`/`100` and all unit tests pass)
  - `wc -l skills/from-scratch/SKILL.md skills/from-scratch/references/iterate.md AGENTS.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md), [AGENTS.md](../AGENTS.md), [.planning/README.md](./README.md).
