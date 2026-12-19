# 🧭 Project Rules — from-scratch

## 🎯 Ordered Source of Truth (SSoT)

When artifacts disagree, fix the stale side immediately:

1. Deterministic checks (`python3 scripts/verify_skill.py --root .`) and empirical validation.
2. Enduring docs ([README.md](./README.md), [docs/design-and-validation.md](./docs/design-and-validation.md)).
3. Active plans ([.planning/README.md](./.planning/README.md), `.planning/P<NN>-*.md`).
4. Skill & shim ([skills/from-scratch/](./skills/from-scratch/), [.agents/skills/from-scratch/SKILL.md](./.agents/skills/from-scratch/SKILL.md)).

## 🛡️ Hard Invariants

- **Guardrails Over Fixed Methodology:** Never prescribe a fixed methodology, document template, or plan-tracking tool.
- **Standalone Payload & Shim Parity:** `skills/from-scratch/` is self-contained (zero escaping links); `.agents/skills/from-scratch/SKILL.md` is a non-symlinked forwarding file with `1:1` frontmatter parity.
- **Offline Stdlib-Only & Safety:** Python 3 stdlib only (`0` third-party packages); `100%` offline default tests; no secrets or personal home paths; human approval before destructive or remote Git actions.

## ⚙️ Canonical Commands

- **Verify all checks & unit tests:** `python3 scripts/verify_skill.py --root .`
- **Scratch directories (gitignored):** `tmp/`, `scratchpad/`.

## ⚡ Iteration Discipline

- **Human Gates & Plan Tracking:** Critiques and questions stay read-only; never rewrite or expand plans without explicit approval. Multi-file or behavioral changes use stateless `.planning/P<NN>-<slug>.md` plans (`1:1` in [.planning/README.md](./.planning/README.md), deleted on close; no `archive/` or `Roadmap`) and pause for approval; trivial single-file fixes take the fast-path.
- **Execution & Pickup:** On cold sessions (`/from-scratch`), read [.planning/README.md](./.planning/README.md) and `git status` first; follow [skills/from-scratch/SKILL.md](./skills/from-scratch/SKILL.md) (atomic steps, verification per edit, doc sync, `1`-sentence pre-tool narration).
