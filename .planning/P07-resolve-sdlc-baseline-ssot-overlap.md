# 🧭 P07 — Resolve SSoT Overlap Between `agentic-sdlc` and `agentic-baseline`

## 1. 🎯 Objective & Scope

- **Problem:** When a repository adopts both `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md`, two concerns appear in both skills without an explicit Single Source of Truth (SSoT) ownership or linking rule:
  1. **Build, run, and verification commands** (`agentic-sdlc` Aspects 3 & 4 vs. `agentic-baseline` Section 4 Canonical Commands in `AGENTS.md`).
  2. **Third-party dependency policy** (`agentic-sdlc` Aspect 3 vs. `agentic-baseline` Section 3 Hard Invariants in `AGENTS.md`).
  Without a clear non-duplication rule, agents risk copying command matrices and dependency rules into both `AGENTS.md` and lifecycle docs, causing SSoT drift.
- **Goals:**
  - Establish **Option A** SSoT ownership across `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md`: executable configs and project lifecycle docs hold the full setup, multi-tier test strategy, and dependency rules, while `AGENTS.md` links to those SSoT files (or lists concise quick-run commands only) without duplicating prose policies.
  - Express the de-duplication rule via **generic artifact referencing** (`docs/`, `CONTRIBUTING.md`, `AGENTS.md`, executable configs) inside `skills/`—zero hardcoded sibling skill names—preserving full standalone usability and the modularity invariant in `docs/skill-review.md`.
  - Document the cross-skill **Skill Boundary & SSoT Ownership Matrix** inside `docs/skill-review.md` (§1 `Goal & Layer Alignment`) so repository maintainers and future skill reviews prevent boundary drift without coupling downstream skills.
- **Boundaries & Non-Goals:**
  - Do not merge `agentic-sdlc` and `agentic-baseline` or alter their distinct trigger modes.
  - Do not decide broader project-level SDLC manifest/discovery conventions (owned by `P02`).
  - Do not modify `skills/planning/` or `.agents/skills/`.
- **Open Design Decisions:** None (all decisions resolved).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `docs/skill-review.md` (Zero Sibling Overlap and Hard Pass/Fail Invariants)
  - `skills/agentic-sdlc/SKILL.md` (lines 21–22, 32–35)
  - `skills/agentic-baseline/SKILL.md` (lines 35, 39)
- **Target Files:**
  - `skills/agentic-sdlc/SKILL.md` — clarify generic SSoT linking for build/verification commands and dependency rules.
  - `skills/agentic-baseline/SKILL.md` — clarify generic SSoT linking vs. concise quick-run commands inside `AGENTS.md` (never duplicating prose policies already documented in repo docs/configs).
  - `docs/skill-review.md` — add a **Skill Boundary & SSoT Ownership Matrix** under `## 🎯 1. Goal & Layer Alignment` documenting primary SSoT owners and boundary/linking rules across `planning`, `agentic-sdlc`, `agentic-baseline`, and the Security gap.
- **Affected Documentation:**
  - `docs/skill-review.md` — updated directly as part of this Plan to persist the catalog boundary & SSoT ownership matrix.
  - `README.md` — no changes required (skill summaries remain accurate).

---

## 3. 🛠️ Implementation Steps

1. Update `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md` to enforce Option A SSoT ownership using generic artifact referencing (zero sibling skill names) while keeping both skills self-contained and harness-agnostic.
2. Add the **Skill Boundary & SSoT Ownership Matrix** to `docs/skill-review.md` under `## 🎯 1. Goal & Layer Alignment`.
3. Run all Section 4 verification checks (including `docs/skill-review.md` deterministic shell checks, cross-skill name-decoupling grep, and `check_plan_index.py`).
4. Commit implementation atomically (`fix(skills): resolve SSoT overlap between agentic-sdlc and agentic-baseline (P07)`).
5. Archive `.planning/P07-resolve-sdlc-baseline-ssot-overlap.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P07 resolve sdlc baseline SSoT overlap`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Run `docs/skill-review.md` Section 4 deterministic shell checks:
    - `wc -lw skills/*/SKILL.md`
    - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/ || true` (empty)
    - `grep -rn '\.planning/' skills/ --exclude-dir=planning || true` (empty)
    - `find .agents/skills -type l || true` (empty)
  - Confirm zero sibling skill name coupling:
    - `grep -rn 'agentic-baseline' skills/agentic-sdlc/ || true` (empty)
    - `grep -rn 'agentic-sdlc' skills/agentic-baseline/ || true` (empty)
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (exits `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Standalone adoption:** Each skill must still ensure build/verification commands and dependency policy are covered when adopted alone without the other skill.
  - **Combined adoption:** When both skills are active, neither should force duplicating the same command table or dependency rules in both `AGENTS.md` and `docs/`.
  - **Executable configs as SSoT:** Both skills must accept linking `Makefile`, `justfile`, `package.json`, or CI configs instead of copying command lists into prose.
- **Mandatory Doc-Sync Check:** Verify `docs/skill-review.md` records the Skill Boundary & SSoT Ownership Matrix with valid relative links and `README.md` remains accurate prior to archival.
