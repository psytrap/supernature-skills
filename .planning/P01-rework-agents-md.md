# 🧭 P01 — Rework `AGENTS.md` to Align With `from-scratch`

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Rework root [AGENTS.md](../AGENTS.md) (`<= 45` lines, cap `100`) so this repository cleanly dogfoods all five Layer-1 AI agent invariants in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) and all four `AGENTS.md` bootstrap items in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) Stage 3 without duplicating skill prose.
- **In-Slice Fixes:**
  1. Complete the 4-tier SSoT map (adding `scripts/` and `tests/` alongside `skills/` and `.agents/` in tier 4, plus the one-canonical-place anti-duplication rule).
  2. Add missing invariants: epistemic honesty (verified outputs vs. hypotheses), context line caps (`SKILL.md <= 75`, `references/*.md <= 90`, `AGENTS.md <= 100`), and standalone payload portability (`skills/from-scratch/` ships via plain-Git folder copy and must never depend on files outside `skills/from-scratch/`).
  3. Split commands by verification layer (`--no-tests` static check, `unittest` unit suite, full `verify_skill.py`, local pre-release clean-room Git-copy smoke check in `tmp/`, and human-gated `git tag` / `git push`).
  4. Align iteration workflow with [iterate.md](../skills/from-scratch/references/iterate.md): route lifecycle/audit work via [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) (plus 1-file fast-path), keep `.planning/P<NN>-<slug>.md` human approval gate + delete-on-close pruning, failing-test-first for script edits, `1`-root-cause fixes, re-plan stop trigger, and co-evolving truth sync.
- **Cut-Line (Out of Scope):** Do not edit `skills/from-scratch/**`, `.agents/skills/from-scratch/SKILL.md`, `scripts/verify_skill.py`, or `tests/test_verify_skill.py`.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Target Structure (`4` sections in `AGENTS.md`, title `# 🧭 Project Rules — from-scratch-skills`):**
  1. `## 🎯 Ordered Source of Truth (SSoT)` — 4-tier conflict-resolution order + one-place-per-fact rule.
  2. `## 🛡️ Hard Invariants` — agent invariants vs. adaptive methods, standalone payload portability & `1:1` non-symlinked shim parity, context line budgets (`75` / `90` / `100`), `100%` offline Python 3 stdlib-only scripts, epistemic honesty, secret/home-path hygiene, and human approval before destructive or remote Git actions.
  3. `## ⚙️ Verification & Staging Commands` — runnable commands per layer (`--no-tests` static check, `unittest`, full `verify_skill.py`, local clean-room Git-copy smoke check in `tmp/`), plus human-gated `git tag -a vX.Y` and `git push`.
  4. `## ⚡ Iteration Workflow` — link [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) for fast-path vs. `.planning/P<NN>-<slug>.md` approval gate, atomic failing-test-grounded steps, `1`-root-cause fixes, re-plan stop trigger, co-evolving truth sync, and delete-on-close pruning.
- **Trade-Off:** Link [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) and [docs/design-and-validation.md](../docs/design-and-validation.md) instead of repeating workflow prose inline so always-on context stays `< 45` lines.

## 📋 3. Ordered Atomic Steps

1. Rewrite [AGENTS.md](../AGENTS.md) (`<= 45` lines).
2. Run `python3 scripts/verify_skill.py --root . --no-tests` and `python3 scripts/verify_skill.py --root .`.
3. Confirm [README.md](../README.md) and [docs/design-and-validation.md](../docs/design-and-validation.md) remain consistent (`No documentation affected` expected).
4. Delete `.planning/P01-rework-agents-md.md`, remove its row from [.planning/README.md](./README.md), re-run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root . --no-tests` (exits `0`)
  - `python3 -B -m unittest discover -s tests -p 'test_*.py' -v` (`7/7` tests pass)
  - `python3 scripts/verify_skill.py --root .` (exits `0`)
  - `wc -l AGENTS.md` (`<= 45` lines, cap `100`)
- **Truth-Sync Targets:** [AGENTS.md](../AGENTS.md) and [.planning/README.md](./README.md) (pruned on close); check [README.md](../README.md) and [docs/design-and-validation.md](../docs/design-and-validation.md).
