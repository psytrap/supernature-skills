# 📋 Planning

- **Stateless `1:1` index:** Open `P<NN>-<slug>.md` files match `## Open Plans` `1:1` (no `Status:` or `Progress:` fields inside plan files).
- **Archival:** Delete finished plan on close and remove its row from `## Open Plans`.
- **Roadmap:** None.

## Open Plans

| Plan | Summary |
| :--- | :--- |
| [P05](./P05-add-security-practices.md) | Add proportional `### 🛡️ Security` sanity checks and high-risk audit escalation boundary to `from-scratch`. |
| [P06](./P06-add-project-versioning.md) | Add Git-tag versioning, `CHANGELOG.md` release gate, and optional tag-pinned install instructions. |
| [P07](./P07-create-engineering-practices-catalog.md) | Add on-demand `skills/from-scratch/references/practices.md` catalog for proposing proportional engineering practices. |
| [P08](./P08-plan-md-template-suggestion.md) | Add a Rolling `PLAN.md` template suggestion to `from-scratch-plan` (placeholder). |
| `P09` | *(next ID)* |

## Plan Template

```markdown
# P<NN>: <Title>

## Scope
- **Goal:** <What changes and why>
- **Non-Goals:** <What stays untouched>
- **Files:** `<path/to/file>`

## Steps
1. <Concrete, ordered step>

## Verification
- <Self-contained `skills/<name>/` folder>
- <Hygiene check (no secrets or personal paths) and `README.md` / `AGENTS.md` doc sync, or "No docs affected">
```
