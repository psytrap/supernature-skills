# 🧭 supernature

Software development guardrails for AI coding agents. Before building, clarify the problem to be solved and choose suitable engineering practices for work breakdown and iterative implementation. Human decision gates, bounded context, and verification keep code, tests, and documentation aligned with intent.

## 🔴 Non-Goals

- **Excessive ceremonial overhead:** Do not impose heavy process, bloated documentation, or multi-step planning where lean execution suffices.
- **Fixed methodology:** Do not prescribe a single development methodology, document template, or plan-tracking tool.
- **Replacing human judgment:** Do not automate away human decisions on scope, trade-offs, architecture, or release accountability.
- **Restating baseline agent capabilities:** Do not pad skills or `AGENTS.md` with mechanics modern coding agents already perform on their own (such as discovering standard build configs or running local edit-test-lint loops).

## 🤖 AI Agent Constraints

AI coding agents require clear guardrails, thorough testing, and clean documentation to become reliable and steerable under these constraints:

1. **No cross-session memory:** Every session starts cold; unrecorded intent, architectural boundaries, and active state vanish between runs.
2. **Degraded attention under context bloat:** Oversized rules, noisy docs, and leftover plans dilute focus and cause instructions to be ignored.
3. **Silent guessing and hidden trade-offs:** Agents guess past unclear goals and bury competing design choices instead of surfacing them for a human decision.
4. **Uncontrolled blast radius:** Agents bundle sweeping multi-file edits or unrequested changes into one pass, making failures hard to isolate, verify, or revert.
5. **Artifact drift:** Agents optimize locally for the immediate prompt, duplicating facts across files and leaving implementation, tests, documentation, and project intent out of sync.

## 🧭 Skills

Run `/supernature` for initial repository setup and during development to collect and codify engineering practices, run sanity checks, and review changes:

| Skill | When to Trigger | What It Does |
| :--- | :--- | :--- |
| **[supernature](./skills/supernature/SKILL.md)** | Setup and ongoing development (practices, docs, tests, releases, diff review) | Collects explicit and implicit repo practices read-only, confirms with the user before codifying them in `.agents/supernature.md`, and reuses `.agents/supernature.md` directly on subsequent runs without rescanning the project—checking planning and lifecycle hooks, running targeted or comprehensive sanity checks (`Docs`, `Testing & Delivery`, `Diff Review`), and evaluating practices fit. |
| **[supernature-plan](./skills/supernature-plan/SKILL.md)** | Setting up planning in a repo, or creating, updating, and closing plans | Checks existing planning setup read-only, helps pick a proportional tracking level (`Inline`, `PLAN.md`, `.planning/`, or external tracker), wires always-on planning rules into `AGENTS.md`, and manages plans.<br><br>Can be used alongside `supernature` or installed standalone. |

## 🚀 Install / Update

Copy skills into `.agents/skills/` in any repository via plain Git copy (add `--branch <tag>` to `git clone` to pin a tagged release; installed copies record `metadata.version` in `SKILL.md`):

```bash
git clone --depth 1 https://github.com/psytrap/supernature-skills.git /tmp/supernature-skills \
  && mkdir -p .agents/skills \
  && rm -rf .agents/skills/supernature .agents/skills/supernature-plan \
  && cp -r /tmp/supernature-skills/skills/supernature /tmp/supernature-skills/skills/supernature-plan .agents/skills/ \
  && rm -rf /tmp/supernature-skills
```

To inspect version deltas, [CHANGELOG.md](./CHANGELOG.md) (`/tmp/supernature-skills/CHANGELOG.md`), and file diffs before replacing an existing copy (prior to `cp -r`):

```bash
grep -H '^  version:' .agents/skills/*/SKILL.md /tmp/supernature-skills/skills/*/SKILL.md
diff -ru /tmp/supernature-skills/skills/<skill-name> .agents/skills/<skill-name>
```

If an upstream release includes a `Migration` note in [CHANGELOG.md](./CHANGELOG.md), re-run `/supernature` (refresh) or `/supernature-plan` after `cp -r` to reconcile `.agents/supernature.md` and `AGENTS.md` hooks read-only.

## 📂 Repository Layout

- [skills/supernature/SKILL.md](./skills/supernature/SKILL.md) & [references/practices.md](./skills/supernature/references/practices.md) — Engineering practices discovery, on-demand practices catalog, repository sanity checks, and diff review skill.
- [skills/supernature-plan/SKILL.md](./skills/supernature-plan/SKILL.md), [references/plan-md.md](./skills/supernature-plan/references/plan-md.md), [references/planning-readme.md](./skills/supernature-plan/references/planning-readme.md), & [references/templates.md](./skills/supernature-plan/references/templates.md) — Standalone planning module and `PLAN.md` / `.planning/` templates.
- [.agents/supernature.md](./.agents/supernature.md) — Codified engineering practices index and verification checks.
- [.agents/skills/supernature/SKILL.md](./.agents/skills/supernature/SKILL.md) & [.agents/skills/supernature-plan/SKILL.md](./.agents/skills/supernature-plan/SKILL.md) — Repo-local forwarding files pointing to `skills/`.
- [tests/scenarios.md](./tests/scenarios.md) — Scenario test suite for verifying skill workflows, gates, and contracts.
- [.planning/README.md](./.planning/README.md) — Flat `1:1` index of active change plans (deleted on completion).
- [AGENTS.md](./AGENTS.md) — Always-on repository rules.
- [CHANGELOG.md](./CHANGELOG.md) — Versioning rules, release checklist, and release history.
- [LICENSE](./LICENSE) — Beerware License (Revision 42).
