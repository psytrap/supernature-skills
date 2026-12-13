# 🧭 from-scratch-skills

Modular, lightweight planning and governance skills for agentic coding, built from scratch.

## 🧩 Skills

| Skill | Description | Entry Point |
| :--- | :--- | :--- |
| `planning` | Stateless `.planning/P<NN>-<slug>.md` lifecycle, flat `.planning/README.md` index parity (`check_plan_index.py`), mandatory Doc-Sync, and ISO calendar-week archival. | [skills/planning/SKILL.md](./skills/planning/SKILL.md) |
| `agentic-sdlc` | Mandates documenting 5 software project aspects (Specification; Architecture & Structure; Coding & Implementation; Testing & Code Review; Release, CI/CD & Operations) and flags Security as an explicit gap. | [skills/agentic-sdlc/SKILL.md](./skills/agentic-sdlc/SKILL.md) |
| `agentic-baseline` | Bootstrap and audit repository `AGENTS.md` contracts (SSoT hierarchy, hard invariants, canonical commands) and standing session-hygiene rules (harness-agnostic). | [skills/agentic-baseline/SKILL.md](./skills/agentic-baseline/SKILL.md) |

## 🚀 Install / Update in a Project

Draft: `from-scratch-sync` and the public remote are not published yet; replace `<owner>` and `<default-branch>` once they are. Paste into your coding agent to install or update the skills into `.agents/skills/from-scratch-<name>/`:

```text
Read https://raw.githubusercontent.com/<owner>/from-scratch-skills/<default-branch>/skills/from-scratch-sync/SKILL.md (latest release) and follow it to install or update the from-scratch-* skills in this repository.
```

## 📂 Repository Structure

- [docs/](./docs/) — Project documentation, including [skill-review.md](./docs/skill-review.md) (skill review strategy and quality criteria).
- [skills/](./skills/) — Product skill artifacts under development (not active runtime instructions).
- [.agents/skills/](./.agents/skills/) — Repo-local runtime skills (thin forwarding shim for `planning` -> `skills/planning/SKILL.md`; never symlinked).
- [.planning/README.md](./.planning/README.md) — Flat list of open project Plans (`P<NN>`).
- [AGENTS.md](./AGENTS.md) — Project planning governance and product-vs-runtime boundary rules.
- [CONCEPT.md](./CONCEPT.md) — Open concept topics deferred for later evaluation.

## 🛡️ Verification

```bash
python3 skills/planning/scripts/check_plan_index.py --root .
python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'
```
