# 🧭 supernature-skills

Modular, lightweight planning and governance skills for agentic coding, built from scratch.

## 🧩 Skills

| Skill | Description | Entry Point |
| :--- | :--- | :--- |
| `supernature-planning` | Stateless `.planning/P<NN>-<slug>.md` lifecycle, flat `.planning/README.md` index parity (`check_plan_index.py`), optional inline `## 🗺️ Roadmap` in `.planning/README.md`, mandatory Doc-Sync, and ISO calendar-week archival. | [skills/supernature-planning/SKILL.md](./skills/supernature-planning/SKILL.md) |
| `supernature-sdlc` | Mandates documenting 5 software project aspects (Specification; Architecture & Structure; Coding & Implementation; Testing & Code Review; Release, CI/CD & Operations) and flags Security as an explicit gap. | [skills/supernature-sdlc/SKILL.md](./skills/supernature-sdlc/SKILL.md) |
| `supernature-baseline` | Two-layer baseline: (1) Bootstrap & audit repository `AGENTS.md` contracts (SSoT hierarchy, hard invariants, canonical commands) and (2) standing session-hygiene rules (repo-scoped in `AGENTS.md`). | [skills/supernature-baseline/SKILL.md](./skills/supernature-baseline/SKILL.md) |
| `supernature-setup` | Agent-driven downstream setup, live configuration overview, and update from upstream `main` (`VERSION`, `diff` drift backup/merge/dump, per-release `migration.md`, managed `AGENTS.md` block with per-line toggles). | [skills/supernature-setup/SKILL.md](./skills/supernature-setup/SKILL.md) |
| `supernature-scope` | Domain-agnostic two-round goal framing (`README.md` primary) and deductive decomposition via human-in-the-loop method selection (`references/methods.md`). | [skills/supernature-scope/SKILL.md](./skills/supernature-scope/SKILL.md) |

## 🚀 Install / Update in a Project

Draft: the public remote is not published yet. Paste into your coding agent to install or update the skills into `.agents/skills/supernature-<name>/`:

```text
Read https://raw.githubusercontent.com/psytrap/supernature-skills/main/skills/supernature-setup/SKILL.md (latest on main) and follow it to install or update the supernature-* skills in this repository.
```

Once installed, ask your agent to `configure supernature` anytime to inspect status, toggle `AGENTS.md` trigger lines, or update/remove skills.

## 📂 Repository Structure

- [docs/](./docs/) — Project documentation: [skill-review.md](./docs/skill-review.md) (5-method evaluation taxonomy, audit criteria, dry-run validation, and deterministic checks) and [releasing.md](./docs/releasing.md) (`vX.Y` release checklist and managed `AGENTS.md` block contract).
- [skills/](./skills/) — Product skill artifacts under development (not active runtime instructions).
- [.agents/skills/](./.agents/skills/) — Repo-local runtime skills (thin forwarding shims for `supernature-planning`, `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` -> `skills/`, plus a vendoring guard for `supernature-setup` allowing local `AGENTS.md` configuration; never symlinked).
- [.planning/README.md](./.planning/README.md) — Flat list of open project Plans (`P<NN>`).
- [AGENTS.md](./AGENTS.md) — Project planning governance and product-vs-runtime boundary rules.
- [CONCEPT.md](./CONCEPT.md) — Open concept topics deferred for later evaluation.
- [LICENSE](./LICENSE) — Beerware License (Revision 42).

## 🛡️ Verification

```bash
python3 skills/supernature-planning/scripts/check_plan_index.py --root .
python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py'
```
