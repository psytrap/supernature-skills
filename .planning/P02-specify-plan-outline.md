# 🧭 P02 — Specify Plan Outline in `.planning/README.md`

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Define the canonical 4-section `P<NN>-<slug>.md` plan outline directly inside [.planning/README.md](./README.md) as the Single Source of Truth, enforce those 4 headings deterministically in [scripts/verify_skill.py](../scripts/verify_skill.py) (+ unit tests in [tests/test_verify_skill.py](../tests/test_verify_skill.py)), and note in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) (`Structured .planning/ Directory`) that `.planning/README.md` records a project's plan outline alongside the flat `1:1` open-plan table.
- **Cut-Line (Out of Scope):** Do not add `.planning/archive/` or `## Roadmap`; do not force this specific 4-heading wording onto downstream repositories using other tracking methods (`skills/from-scratch/` stays method-agnostic, only noting that `.planning/README.md` defines a `.planning/` repo's plan outline).

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Canonical Outline Recorded in `.planning/README.md` (`~15` lines total):**
  - Title `# <emoji> P<NN> — <Title>` (filename `P<NN>-<ascii-kebab-slug>.md`, zero lifecycle metadata lines).
  - Four required `##` sections (aligned `1:1` with `iterate.md` Step 2 and `P01`):
    1. `Outcome & Cut-Line` — observable outcome and explicit out-of-scope boundaries.
    2. `Design, Invariants & Trade-Offs` — target shape, preserved invariants, failure modes, and key trade-offs.
    3. `Ordered Atomic Steps` — small, verifiable file/module steps (ending with plan deletion on close).
    4. `Verification & Truth-Sync Targets` — exact verification commands and docs/contracts to sync.
- **Deterministic Enforcement (`scripts/verify_skill.py`):** In `check_planning()`, verify every open `.planning/P<NN>-*.md` contains `##` headings covering all four sections (`Outcome & Cut-Line`, `Design, Invariants & Trade-Offs`, `Ordered Atomic Steps`, `Verification & Truth-Sync Targets`, allowing optional emoji and `1.`..`4.` prefix) and update `make_repo()` / `test_planning_parity_statelessness_and_no_archive` in `tests/test_verify_skill.py` to test missing-section rejection.
- **Trade-Off:** Keeping the outline in `.planning/README.md` (linked from `AGENTS.md`) avoids bloating always-on `AGENTS.md` while placing the template in the exact file an agent opens when creating or registering a plan.

## 📋 3. Ordered Atomic Steps

1. Add a failing unit test in [tests/test_verify_skill.py](../tests/test_verify_skill.py) asserting that an open `P<NN>-*.md` plan missing any of the 4 required sections fails `verify_skill()` (`MISSING PLAN SECTION`), then implement the heading check in [scripts/verify_skill.py](../scripts/verify_skill.py) (`check_planning()`).
2. Update [.planning/README.md](./README.md) to document the 4-section `P<NN>-<slug>.md` outline above the open-plans table (using code spans, zero fake `./P*.md` links).
3. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) (`0` net lines added) so the `Structured .planning/ Directory` option notes defining the plan outline + flat `1:1` table in `.planning/README.md`, and sync [docs/design-and-validation.md](../docs/design-and-validation.md).
4. Close `P02`: delete `.planning/P02-specify-plan-outline.md`, remove its row from [.planning/README.md](./README.md) (leaving any still-open sibling plans intact), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 -B -m unittest discover -s tests -p 'test_*.py' -v` (all tests pass, including new missing-section test)
  - `python3 scripts/verify_skill.py --root .` (exits `0`; confirms any remaining open plans satisfy the 4-section outline check)
- **Truth-Sync Targets:** [.planning/README.md](./README.md), [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md), [docs/design-and-validation.md](../docs/design-and-validation.md) (check [AGENTS.md](../AGENTS.md) if `P01` has already run).
