# 🧭 P07 — Resolve SSoT Overlap Between `agentic-sdlc` and `agentic-baseline`

## 1. 🎯 Objective & Scope

- **Problem:** When a repository adopts both `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md`, two concerns appear in both skills without an explicit Single Source of Truth (SSoT) ownership or linking rule:
  1. **Build, run, and verification commands** (`agentic-sdlc` Aspects 3 & 4 vs. `agentic-baseline` Section 4 Canonical Commands in `AGENTS.md`).
  2. **Third-party dependency policy** (`agentic-sdlc` Aspect 3 vs. `agentic-baseline` Section 3 Hard Invariants in `AGENTS.md`).
  Without a clear non-duplication rule, agents risk copying command matrices and dependency rules into both `AGENTS.md` and lifecycle docs, causing SSoT drift.
- **Goals:**
  - Establish Option A SSoT ownership across `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md`: executable configs and project lifecycle docs hold the full setup, multi-tier test strategy, and dependency rules, while `AGENTS.md` links to those SSoT files (or lists concise quick-run commands only) without duplicating prose policies.
  - Preserve full standalone usability when either skill is adopted without the other.
  - Preserve the hard modularity invariant in `docs/skill-review.md` (zero hard cross-skill dependencies).
- **Boundaries & Non-Goals:**
  - Do not merge `agentic-sdlc` and `agentic-baseline` or alter their distinct trigger modes.
  - Do not decide broader project-level SDLC manifest/discovery conventions (owned by `P02`).
  - Do not modify `skills/planning/` or `.agents/skills/`.
- **Open Design Decisions:**
  1. **Generic vs. Named Cross-Referencing:** Confirm expressing the de-duplication rule generically (*"link to existing repository docs, `AGENTS.md`, or executable configs rather than duplicating"*) rather than naming the sibling skill directly (preserving strict cross-skill decoupling).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `docs/skill-review.md` (Zero Sibling Overlap and Hard Pass/Fail Invariants)
  - `skills/agentic-sdlc/SKILL.md` (lines 21–22, 32–35)
  - `skills/agentic-baseline/SKILL.md` (lines 35, 39)
- **Target Files:**
  - `skills/agentic-sdlc/SKILL.md` — clarify SSoT linking for build/verification commands and dependency rules.
  - `skills/agentic-baseline/SKILL.md` — clarify SSoT linking vs. inline command/policy authoring inside `AGENTS.md`.
- **Affected Documentation:** `No documentation affected` (rationale: `README.md` skill summaries and `docs/skill-review.md` remain accurate; update `README.md` only if a skill's summary scope changes).

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decision 1 (Generic vs. Named Cross-Referencing) with the user before editing either skill.
2. Update `skills/agentic-sdlc/SKILL.md` and `skills/agentic-baseline/SKILL.md` to enforce Option A SSoT ownership (project docs/executable configs as primary SSoT; `AGENTS.md` links rather than duplicating prose policies) while keeping both skills self-contained and harness-agnostic.
3. Run all Section 4 verification checks (including `docs/skill-review.md` deterministic shell checks and `check_plan_index.py`).
4. Doc-Sync check: confirm `README.md` summaries remain accurate (or sync if changed) and record verification before archival.
5. Commit implementation atomically (`fix(skills): resolve SSoT overlap between agentic-sdlc and agentic-baseline (P07)`).
6. Archive `.planning/P07-resolve-sdlc-baseline-ssot-overlap.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P07 resolve sdlc baseline SSoT overlap`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Run `docs/skill-review.md` Section 4 deterministic shell checks:
    - `wc -lw skills/*/SKILL.md`
    - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/ || true` (empty)
    - `grep -rn '\.planning/' skills/ --exclude-dir=planning || true` (empty)
    - `find .agents/skills -type l || true` (empty)
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (exits `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Standalone adoption:** Each skill must still ensure build/verification commands and dependency policy are covered when adopted alone without the other skill.
  - **Combined adoption:** When both skills are active, neither should force duplicating the same command table or dependency rules in both `AGENTS.md` and `docs/`.
  - **Executable configs as SSoT:** Both skills must accept linking `Makefile`, `justfile`, `package.json`, or CI configs instead of copying command lists into prose.
- **Mandatory Doc-Sync Check:** Confirm `README.md` remains accurate (or synced) prior to archival.
