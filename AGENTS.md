# 🧭 Project Rules — from-scratch

## 🎯 Ordered Source of Truth (SSoT)

When artifacts disagree, surface the conflict and fix the stale side immediately:

1. Deterministic checks (`python3 scripts/verify_skill.py --root .`) and empirical validation outputs.
2. Enduring design & contract docs ([README.md](./README.md), [docs/design-and-validation.md](./docs/design-and-validation.md)).
3. Active change plans ([.planning/README.md](./.planning/README.md) and `.planning/P<NN>-*.md`).
4. Product skill & references ([skills/from-scratch/](./skills/from-scratch/)) and repo-local shim ([.agents/skills/from-scratch/SKILL.md](./.agents/skills/from-scratch/SKILL.md)).

## 🛡️ Hard Invariants

- **Agent Invariants Over Dogmatic Methods:** Strictly separate AI agent invariants from engineering methodology; zero forced planning directories, fixed SDLC templates, or PM framework lock-in.
- **Product vs. Shim Isolation:** `.agents/skills/from-scratch/SKILL.md` is a regular forwarding file (zero symlinks) maintaining `1:1` frontmatter parity with `skills/from-scratch/SKILL.md`.
- **Offline Stdlib-Only & Safety:** Scripts use Python 3 standard library only (`0` third-party packages); default tests stay `100%` offline; never commit secrets or personal home paths; require human confirmation before destructive or remote Git mutations.

## ⚙️ Canonical Commands

- **Verify skill, shims, hygiene & unit tests:** `python3 scripts/verify_skill.py --root .`
- **Build & live integration suites:** `N/A` (static Markdown skill + stdlib verification suite).
- **Scratch directory:** `tmp/` (gitignored).

## ⚡ Iteration Discipline

- **Plan Tracking & Human Gate:** For multi-file or behavioral changes, create a stateless `.planning/P<NN>-<slug>.md` plan registered `1:1` in [.planning/README.md](./.planning/README.md) and **wait for explicit human approval** before executing; delete the completed plan file and its table row on close (no `archive/`, no `Roadmap`). Trivial single-file fixes use the fast-path.
- **Execution:** Follow [skills/from-scratch/SKILL.md](./skills/from-scratch/SKILL.md): atomic edits (`1` cohesive unit per step), narrowest deterministic verification after each edit, co-evolving doc sync, and concise `1`-sentence pre-tool narration citing paths.
