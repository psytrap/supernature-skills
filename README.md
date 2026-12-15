# 🧭 from-scratch

Method-agnostic software project initiation, framing, iterative planning, verified development, and repository alignment built around AI agent constraints.

## 🎯 Purpose & Non-Goals

- **🟢 Purpose:** Counter five structural AI agent failure modes—session amnesia, finite context decay, sycophantic premature coding, unverified thrashing, and silent doc rot—without locking repositories into rigid planning directories, fixed documentation templates, or CLI wrappers.
- **🔴 Explicit Non-Goals:**
  - No CLI installers, SDKs, lockfiles, or runtime daemons.
  - No forced planning directory layout or fixed SDLC file checklist.
  - No PM textbook menus or harness-specific slash commands/tool primitives.
  - No managed HTML marker blocks in `AGENTS.md`.

## 🧩 Architecture: Hard Agent Invariants + Adaptive Flows

- **🛡️ Layer 1 — Always-Active Invariants ([SKILL.md](./skills/from-scratch/SKILL.md)):** Externalized SSoT, compact context economy, human decision gates, atomic multi-tier empirical verification, and co-evolving truth sync.
- **🔄 Layer 2 — Progressive Flows (Loaded Only When Active):**
  - [initiate.md](./skills/from-scratch/references/initiate.md) (`0 -> 1`): Problem/non-goal framing, proportional human-gated foundation selection across 4 adaptive axes (including inline plans, rolling `PLAN.md`, `.planning/` with optional `archive/` and `## Roadmap`, or external trackers + ADRs), lean anchor bootstrap, and initial vertical slices.
  - [iterate.md](./skills/from-scratch/references/iterate.md) (`1 -> N`): Slice carving against non-goals, human-gated planning in the repo's chosen format, reproducer/test-grounded atomic loop, truth sync, and context pruning.
  - [align.md](./skills/from-scratch/references/align.md) (Audit): Read-only reality mapping and proportional remediation for existing or drifting repositories.

## 🚀 Install / Update (Plain Git Copy)

Copy `skills/from-scratch` into `.agents/skills/from-scratch` in any repository:

```bash
git clone --depth 1 https://github.com/psytrap/from-scratch-skills.git /tmp/from-scratch-skills \
  && mkdir -p .agents/skills \
  && rm -rf .agents/skills/from-scratch \
  && cp -r /tmp/from-scratch-skills/skills/from-scratch .agents/skills/from-scratch \
  && rm -rf /tmp/from-scratch-skills
```

To inspect upstream changes before replacing an existing copy, run `diff -ru /tmp/from-scratch-skills/skills/from-scratch .agents/skills/from-scratch` prior to `cp -r`.

## 📂 Repository Layout

- [skills/from-scratch/SKILL.md](./skills/from-scratch/SKILL.md) — Unified skill entry point (Layer 1 invariants + progressive router).
- [skills/from-scratch/references/initiate.md](./skills/from-scratch/references/initiate.md) — Flow A: project initiation and framing (`0 -> 1`).
- [skills/from-scratch/references/iterate.md](./skills/from-scratch/references/iterate.md) — Flow B: iterative planning and verified development (`1 -> N`).
- [skills/from-scratch/references/align.md](./skills/from-scratch/references/align.md) — Flow C: repository audit and re-alignment.
- [.agents/skills/from-scratch/SKILL.md](./.agents/skills/from-scratch/SKILL.md) — Repo-local forwarding shim (`1:1` frontmatter parity).
- [docs/design-and-validation.md](./docs/design-and-validation.md) — Architectural rationale, context budgets, and validation protocol.
- [.planning/README.md](./.planning/README.md) — Flat 1:1 index of active change plans (deleted on completion).
- [scripts/verify_skill.py](./scripts/verify_skill.py) & [tests/test_verify_skill.py](./tests/test_verify_skill.py) — Deterministic verifier and offline test suite.
- [AGENTS.md](./AGENTS.md) — Repository rules and canonical commands.
- [LICENSE](./LICENSE) — Beerware License (Revision 42).
