# P19: Evaluate Non-SWE & Hybrid Project Aspects Beyond Baseline `N/A` Rule

## Scope
- **Goal:** Evaluate whether `supernature` needs further non-SWE / hybrid domain guidance (e.g., hardware/electronics, mechanical/CAD, firmware/physical safety, scientific/ML research, documentation/content, ops/infrastructure) beyond the baseline `N/A` + domain-invariants note already shipped in `skills/supernature/references/practices.md#L6`.
- **Non-Goals:** Turning `supernature` into a domain-specific textbook for hardware, ML, or compliance, or replacing core SWE/agentic guardrails.
- **Files:**
  - `skills/supernature/references/practices.md`
  - `skills/supernature/SKILL.md` *(if wording changes are warranted)*
  - `README.md` *(only if project scope or non-goals change)*

## Steps
1. Audit `skills/supernature/SKILL.md` and `skills/supernature/references/practices.md` (taking `practices.md#L6` as baseline) against non-SWE and hybrid project scenarios (physical/hardware safety & bring-up, measurement/reproducibility in research/data, editorial/source-of-truth workflows in docs-only repos, operational runbooks).
2. Confirm one of three outcomes with the user:
   - Existing `practices.md#L6` note is sufficient as-is (close `P19` with zero skill edits).
   - Generalize specific SWE-only phrasing in `SKILL.md` or `practices.md` category rows so hybrid repos map more cleanly.
   - Explicitly scope `supernature` to software/hybrid repos in `README.md` and mark pure non-SWE repos as a non-goal.
3. Apply any approved adjustments and close `P19` by deleting `.planning/P19-non-swe-practices-evaluation.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- `README.md` doc sync if project scope or non-goals change; otherwise no docs affected.
