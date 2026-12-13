# 🧭 from-scratch-skills

Modular, lightweight planning and governance skills for agentic coding, built from scratch.

## 🧩 Skills

| Skill | Description | Entry Point |
| :--- | :--- | :--- |
| `from-scratch-planning` | Stateless `.planning/P<NN>-<slug>.md` lifecycle, flat `.planning/README.md` index parity (`check_plan_index.py`), optional `.planning/ROADMAP.md`, mandatory Doc-Sync, and ISO calendar-week archival. | [skills/from-scratch-planning/SKILL.md](./skills/from-scratch-planning/SKILL.md) |
| `from-scratch-sdlc` | Mandates documenting 5 software project aspects (Specification; Architecture & Structure; Coding & Implementation; Testing & Code Review; Release, CI/CD & Operations) and flags Security as an explicit gap. | [skills/from-scratch-sdlc/SKILL.md](./skills/from-scratch-sdlc/SKILL.md) |
| `from-scratch-baseline` | Bootstrap and audit repository `AGENTS.md` contracts (SSoT hierarchy, hard invariants, canonical commands) and standing session-hygiene rules (harness-agnostic). | [skills/from-scratch-baseline/SKILL.md](./skills/from-scratch-baseline/SKILL.md) |
| `from-scratch-sync` | Agent-driven downstream setup and update from upstream `main` (`VERSION`, `diff` drift backup/merge/dump, breaking `X` migrations, managed `AGENTS.md` block). | [skills/from-scratch-sync/SKILL.md](./skills/from-scratch-sync/SKILL.md) |

## 🚀 Install / Update in a Project

Draft: the public remote is not published yet; replace `<owner>` once it is. Paste into your coding agent to install or update the skills into `.agents/skills/from-scratch-<name>/`:

```text
Read https://raw.githubusercontent.com/<owner>/from-scratch-skills/main/skills/from-scratch-sync/SKILL.md (latest on main) and follow it to install or update the from-scratch-* skills in this repository.
```

## 📂 Repository Structure

- [docs/](./docs/) — Project documentation: [skill-review.md](./docs/skill-review.md) (skill review strategy and quality criteria) and [releasing.md](./docs/releasing.md) (`vX.Y` release checklist and managed `AGENTS.md` block contract).
- [CHANGELOG.md](./CHANGELOG.md) — Release history (`vX.Y`) and breaking (`X`) migration steps.
- [skills/](./skills/) — Product skill artifacts under development (not active runtime instructions).
- [.agents/skills/](./.agents/skills/) — Repo-local runtime skills (thin forwarding shim for `from-scratch-planning` -> `skills/from-scratch-planning/SKILL.md`; never symlinked).
- [.planning/README.md](./.planning/README.md) — Flat list of open project Plans (`P<NN>`).
- [AGENTS.md](./AGENTS.md) — Project planning governance and product-vs-runtime boundary rules.
- [CONCEPT.md](./CONCEPT.md) — Open concept topics deferred for later evaluation.

## 🛡️ Verification

```bash
python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .
python3 -B -m unittest discover -s skills/from-scratch-planning/tests -p 'test_*.py'
```
