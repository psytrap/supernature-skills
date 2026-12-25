# P20: Add Calibration Guidance for Necessary vs. Unnecessary Practices in Agentic AI

## Scope
- **Goal:** Provide concise, observable calibration guidance so `supernature` (`Workflow` Step 3 and practices selection) can objectively judge which engineering practices are necessary vs. unnecessary ceremony for agentic AI—based on problem complexity, risk/blast radius, cold-session ambiguity, and repo scale.
- **Non-Goals:** Building a rigid scoring rubric or bloating `skills/supernature/SKILL.md` with a long checklist.
- **Files:**
  - `skills/supernature/references/practices.md`
  - `skills/supernature/SKILL.md` *(only if a brief pointer is needed)*

## Steps
1. Confirm compact calibration signals with the user:
   - **Scale & longevity:** spike / single-file utility vs. multi-module repo vs. long-lived production system.
   - **Risk & blast radius:** reversible local edits vs. external I/O, persistent state/migrations, shared/live environments, hardware, or untrusted inputs.
   - **Cold-session failure exposure:** add a practice only where a cold-session agent would otherwise silently guess, violate invariants, or produce hollow tests (preferring mechanical enforcement over prose).
   - **Ceremony cut rule:** flag or drop practices that duplicate tool configs, slow edit-verify loops without catching real failures, or restate baseline agent capabilities.
2. Decide placement (under `## 🧭 Selection & Routing Rules` in `skills/supernature/references/practices.md` vs. inline in `skills/supernature/SKILL.md`) and apply the approved guidance.
3. Close `P20` by deleting `.planning/P20-calibrate-practices-for-agentic-ai.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- No docs affected (`README.md`, `AGENTS.md`, `CHANGELOG.md`).
