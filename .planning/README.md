# 📋 Planning

- **Stateless `1:1` index:** Open `P<NN>-<slug>.md` files match `## Open Plans` `1:1` (no `Status:` or `Progress:` fields inside plan files).
- **Archival:** Delete finished plan on close and remove its row from `## Open Plans`.
- **Roadmap:** None.

## Open Plans

| Plan | Summary |
| :--- | :--- |
| [P05](./P05-add-security-practices.md) | Add proportional `### 🛡️ Security & Privacy` sanity checks and high-risk audit escalation boundary to `supernature`. |
| [P14](./P14-add-archive-md-template.md) | Add a minimal `.planning/archive.md` template to `supernature-plan` for the `Minimal archive` option. |
| [P15](./P15-review-diff-review-hook-aggression.md) | Review and calibrate `Lifecycle Hooks` (`SKILL.md#L27`) so diff-review hooks are proportional and not overly aggressive. |
| [P17](./P17-check-practices-discoverability.md) | Generalize cold-session anchor checks in `SKILL.md` across all active practices indexed in `.agents/supernature.md`. |
| [P19](./P19-non-swe-practices-evaluation.md) | Evaluate whether non-SWE and hybrid projects need guidance beyond the baseline `N/A` rule in `practices.md#L6`. |
| [P20](./P20-calibrate-practices-for-agentic-ai.md) | Add observable calibration guidance to judge necessary practices vs. unnecessary ceremony for agentic AI. |
| [P21](./P21-add-context-preserving-delegation.md) | Add opt-in `Context-Preserving Delegation` row and `Exclusion Filter` clarification to `practices.md`. |
| [P22](./P22-reevaluate-skills-against-sota.md) | Re-evaluate `supernature` and `supernature-plan` against SOTA coding models and harnesses in 6 months (`2027-06`) to prune, keep, or reshape. |
| `P24` | *(next ID)* |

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
