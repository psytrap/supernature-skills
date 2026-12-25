# 📋 Planning

- **Stateless `1:1` index:** Open `P<NN>-<slug>.md` files match `## Open Plans` `1:1` (no `Status:` or `Progress:` fields inside plan files).
- **Archival:** Delete finished plan on close and remove its row from `## Open Plans`.
- **Roadmap:** None.

## Open Plans

| Plan | Summary |
| :--- | :--- |
| [P05](./P05-add-security-practices.md) | Add proportional `### 🛡️ Security & Privacy` sanity checks and high-risk audit escalation boundary to `supernature`. |
| [P07](./P07-create-engineering-practices-catalog.md) | Add on-demand `skills/supernature/references/practices.md` catalog for proposing proportional engineering practices. |
| [P14](./P14-add-archive-md-template.md) | Add a minimal `.planning/archive.md` template to `supernature-plan` for the `Minimal archive` option. |
| [P15](./P15-review-diff-review-hook-aggression.md) | Review and calibrate `Lifecycle Hooks` (`SKILL.md#L27`) so diff-review hooks are proportional and not overly aggressive. |
| `P17` | *(next ID)* |

## Plan Template

```markdown
# P<NN>: <Title>

## Scope
- **Goal:** <What changes and why>
- **Non-Goals:** <What stays untouched>
- **Files:**
  - `<path/to/file>`
  - ...

## Steps
1. <Concrete, ordered step>

## Verification
- <Self-contained `skills/<name>/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths>
- <`README.md` / `AGENTS.md` / `CHANGELOG.md` doc sync, or "No docs affected">
```
