# P19: Evaluate Non-SWE Project Aspects for Practices Evaluation & Selection

## Scope
- **Goal:** Evaluate how `supernature` should handle non-SWE project domains and hybrid aspects (e.g., hardware/electronics, mechanical/CAD, firmware/physical safety, scientific/ML research, documentation/content, ops/infrastructure) during practices discovery, fit evaluation, and catalog selection without forcing software-only practices or bloating core guidance.
- **Non-Goals:** Turning `supernature` into a domain-specific textbook for hardware, ML, or compliance, or replacing core SWE/agentic guardrails.
- **Files:**
  - `scratchpad/practices-draft.md` *(or `skills/supernature/references/practices.md` once `P18` lands)*
  - `skills/supernature/SKILL.md` *(if wording changes are warranted)*

## Steps
1. Identify non-SWE and hybrid project aspects where SWE-centric categories or terminology fall short (e.g., physical/hardware safety & bring-up, measurement/reproducibility in research/data, editorial/source-of-truth workflows in docs-only repos, operational runbooks).
2. Evaluate options with the user:
   - Generalize existing category framing/examples so non-SWE aspects map cleanly (marking SWE-only items `N/A`).
   - Add a lightweight domain-adaptation / hybrid-project note or optional domain extension pattern (e.g., prompting the agent to surface domain-specific invariants, safety gates, and verification methods rather than forcing SWE defaults).
   - Keep `supernature` explicitly scoped to software/hybrid repos and document non-SWE boundaries as a non-goal.
3. Apply the approved adjustments and close `P19` by deleting `.planning/P19-non-swe-practices-evaluation.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- `README.md` doc sync if project scope or non-goals change; otherwise no docs affected.
