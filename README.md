# 🧭 from-scratch

Software development guardrails for AI coding agents. Clarify the problem before coding and choose suitable engineering practices for work breakdown and iterative delivery. Human decision gates, bounded context, and verification keep code, tests, and documentation aligned with intent.

## 🤖 AI Agent Constraints

AI coding agents have no tacit memory—they require clear guardrails, thorough testing, and clean documentation to become reliable and steerable:

1. **No cross-session memory:** Every session starts cold; unrecorded intent, architectural boundaries, and active state vanish between runs.
2. **Context bloat degrades attention:** Oversized rules, noisy docs, and leftover plans dilute focus and cause instructions to be ignored.
3. **Guessing on ambiguity and hidden trade-offs:** Agents silently guess past unclear goals and bury design trade-offs instead of surfacing them for a human decision.
4. **Uncontrolled blast radius:** Agents bundle sweeping multi-file edits or unrequested changes into one pass, making failures hard to isolate, verify, or revert.
5. **Failing to sync code, tests, docs, and intent:** Agents optimize locally for the immediate prompt, duplicating facts across files and leaving implementation, tests, documentation, and project intent out of sync.

## 🔴 Non-Goals

- **Excessive ceremonial overhead:** Do not impose heavy process, bloated documentation, or multi-step planning ceremony where lean execution suffices.
- **Fixed methodology:** Do not prescribe a single development methodology, document template, or plan-tracking tool.
- **Replacing human judgment:** Do not automate away human decisions on scope, trade-offs, architecture, or release accountability.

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
