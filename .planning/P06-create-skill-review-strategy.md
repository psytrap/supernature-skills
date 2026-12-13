# 🧭 P06 — Create Skill Review Strategy & Quality Criteria (`docs/`)

## 1. 🎯 Objective & Scope

- **Problem:** `from-scratch-skills` currently has no `docs/` directory and no documented strategy or quality criteria for reviewing whether skills align with the project's core goal (modular, lightweight planning and governance skills for agentic coding) or meet consistent technical quality standards before promotion or catalog growth.
- **Goals:**
  - Establish the repository `docs/` directory.
  - Author a concrete, actionable **Skill Review Strategy & Quality Criteria** document at `docs/skill-review.md` covering:
    1. **Goal & Layer Alignment (Human Rubric):** Verify each skill fits the project's modular, lightweight planning/governance mission, sits in the right layer (always-on rule vs. on-demand skill vs. deterministic script), maintains zero overlap with sibling skills (`planning`, `agentic-sdlc`, `agentic-baseline`), and avoids speculative bloat.
    2. **Skill Quality Criteria (Audit Rubric):** Concrete review dimensions distinguishing **soft targets** for size/style (line/token economy, phrasing) from **hard pass/fail invariants** (valid YAML frontmatter & single-mode trigger precision, modularity & zero unintended `.planning/` or cross-skill coupling, harness portability, explicit scope boundaries/gaps and human-in-the-loop gates, script/test hygiene when scripts exist, `README.md` registration, and leak/symlink isolation checks).
    3. **Baseline-vs-Skill Dry Run (New / Major Skills):** Run a realistic task in a fresh session *without* vs. *with* the skill to confirm it fixes a real failure mode the bare model misses, preventing unnecessary rule bloat.
    4. **Review Workflow & Outcomes:** Define when reviews run (new skill, substantial edit, periodic catalog audit), exact deterministic command checks, and explicit review dispositions (`Pass`, `Revise`, `Merge / Re-layer`, `Drop / Out of Scope`).
  - Register `docs/` in `README.md` (`## 📂 Repository Structure`).
- **Boundaries & Non-Goals:**
  - Do not author a new runtime skill under `skills/` in this Plan (this Plan defines repository documentation under `docs/`).
  - Do not duplicate `P03` (broader governance concepts evaluation) or silently modify existing skills under `skills/` during documentation creation.
  - Do not build heavy CI frameworks or external linting dependencies.
- **Open Design Decisions:**
  1. **Manual Rubric vs. Optional Audit Script:** Confirm Markdown review rubric + shell command checklist only *(lean v1)* vs. adding a stdlib Python catalog-check script (frontmatter, leaks, symlink isolation, `README.md` registration).
  2. **Initial Catalog Pilot Review:** Confirm whether `P06` ends after writing `docs/skill-review.md`, or also runs a baseline review pass against the three existing skills (`planning`, `agentic-sdlc`, `agentic-baseline`).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `README.md` (stated project mission and `## 🧩 Skills` catalog)
  - `AGENTS.md` (planning and product-vs-runtime boundaries)
  - `CONCEPT.md` (`Skill-Authoring Governance` deferred topic)
  - Existing product skills: `skills/planning/SKILL.md`, `skills/agentic-sdlc/SKILL.md`, `skills/agentic-baseline/SKILL.md`
- **Target Files:**
  - `docs/skill-review.md` — Goal & Layer Alignment rubric, Skill Quality Criteria, Baseline-vs-Skill Dry Run protocol, deterministic verification commands, and review workflow/dispositions.
  - Optional (only if selected in Open Design Decision 1): lightweight stdlib audit script + offline unit test.
- **Affected Documentation:**
  - `README.md` — add `docs/` (and link to `docs/skill-review.md`) under `## 📂 Repository Structure`.
  - `CONCEPT.md` — cross-reference `docs/skill-review.md` under `Skill-Authoring Governance` (noting size/style remain soft guidelines in `P06`).

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–2 with the user before creating `docs/`.
2. Create `docs/skill-review.md` defining the Goal & Layer Alignment rubric, Skill Quality Criteria, Baseline-vs-Skill Dry Run protocol, deterministic command checks, and review dispositions.
3. If Decision 1 selects a helper script, implement a stdlib-only check script with offline tests; if Decision 2 selects a pilot review, audit `planning`, `agentic-sdlc`, and `agentic-baseline` against the new criteria and record findings.
4. Run all Section 4 verification checks (relative links, leak grep, `check_plan_index.py`, and script tests if added).
5. Doc-Sync: update `README.md` (`## 📂 Repository Structure`) to list `docs/` and `docs/skill-review.md`, and cross-reference `docs/skill-review.md` in `CONCEPT.md`.
6. Commit implementation atomically (`docs: add skill review strategy and quality criteria (P06)`).
7. Archive `.planning/P06-create-skill-review-strategy.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P06 create skill review strategy`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Verify `docs/` files exist and all relative Markdown links in `docs/` and `README.md` resolve to existing paths.
  - Confirm zero personal path leaks (`grep -rnE '/home/|psytrap' docs/ || true` returns empty).
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Script-bearing vs. instruction-only skills:** Quality criteria must cleanly conditionalize script/test requirements so instruction-only skills (`agentic-sdlc`, `agentic-baseline`) are not penalized for having no `scripts/` folder.
  - **Intentional `.planning/` ownership:** The modularity check (`zero hard .planning/ coupling`) must explicitly exempt the `planning` skill itself.
  - **False-positive bureaucracy:** Review criteria must stay concrete and verifiable (avoid subjective fluff that slows down lightweight skill iteration); Baseline-vs-Skill Dry Runs apply to new or substantially revised skills (not trivial typo or link edits).
- **Mandatory Doc-Sync Check:** Verify both `README.md` (`## 📂 Repository Structure`) and `CONCEPT.md` are synced with valid relative links before archival.
