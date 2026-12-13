# 🧭 P08 — Fix Downstream Script Path & Dogfood `skills/planning/` Directly

## 1. 🎯 Objective & Scope

- **Problem:** `skills/planning/SKILL.md:32` hardcodes `python3 skills/planning/scripts/check_plan_index.py --root . --allow-missing-planning`, breaking downstream installs (e.g., `.agents/skills/planning/`, `.claude/skills/planning/`, or user-global skill directories). In addition, `.agents/skills/planning/` currently duplicates `skills/planning/` as a manual snapshot, causing drift (`Architecture & Target Files` vs. `Design & Target Files`).
- **Goals:**
  - Replace the hardcoded catalog path in `skills/planning/SKILL.md:32` with a skill-directory relative invocation (`python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning`, resolving `scripts/check_plan_index.py` relative to the installed `planning` skill directory).
  - Replace the duplicated `.agents/skills/planning/` copy with a relative symlink `.agents/skills/planning -> ../../skills/planning` so this repository adheres to `skills/planning/SKILL.md` directly with zero duplication while still shadowing any global `planning` skill.
  - Keep `skills/planning/scripts/check_plan_index.py` and its offline unit test suite working from any working directory (`--root .`).
- **Boundaries & Non-Goals:**
  - Do not change the CLI flags or validation semantics of `check_plan_index.py`.
  - Do not symlink other product skills (`agentic-sdlc`, `agentic-baseline`) into `.agents/skills/`.
  - Do not alter repository-local verification commands in `README.md` or `docs/skill-review.md` that intentionally target `skills/planning/scripts/check_plan_index.py`.
- **Open Design Decisions:** None (all decisions resolved).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `skills/planning/SKILL.md` (line 32)
  - `skills/planning/scripts/check_plan_index.py`
  - `AGENTS.md`, `README.md`, `docs/skill-review.md`
- **Target Files:**
  - `skills/planning/SKILL.md` — update line 32 to the portable skill-directory relative `check_plan_index.py` invocation.
  - `.agents/skills/planning` — replace duplicated directory (`SKILL.md`, `scripts/check_plan_index.py`) with relative symlink `../../skills/planning`.
- **Affected Documentation:**
  - `AGENTS.md` — update Planning & Product-vs-Runtime sections to document direct dogfooding via `.agents/skills/planning -> ../../skills/planning` (while keeping all other product skills isolated from `.agents/skills/`).
  - `README.md` — update `.agents/skills/` description under `## 📂 Repository Structure` to reflect the direct `planning` symlink.
  - `docs/skill-review.md` — update `Hygiene & Isolation` invariant and symlink shell check (`find .agents/skills -type l ! -name planning || true`) to explicitly exempt dogfooded `planning`.

---

## 3. 🛠️ Implementation Steps

1. Update `skills/planning/SKILL.md:32` to the portable skill-directory relative `check_plan_index.py` invocation (`python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning`).
2. Remove the duplicated `.agents/skills/planning/` files (`git rm -r .agents/skills/planning`) and create the relative symlink `ln -s ../../skills/planning .agents/skills/planning`.
3. Doc-Sync: update `AGENTS.md`, `README.md`, and `docs/skill-review.md` to reflect the explicit dogfooding symlink for `planning` and isolation for all other `skills/`.
4. Run all Section 4 verification checks (`test -L .agents/skills/planning`, both script paths exit `0`, offline `unittest` suite, leak/isolation checks, and `check_plan_index.py`).
5. Commit implementation atomically (`fix(skills): make planning script path portable and dogfood via symlink (P08)`).
6. Archive `.planning/P08-fix-planning-skill-script-path.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P08 fix planning skill script path`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `test -L .agents/skills/planning && readlink .agents/skills/planning` outputs `../../skills/planning`.
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` exits `0` (resolving cleanly through the symlink).
  - `python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` (all tests pass).
  - `find .agents/skills -type l ! -name planning || true` returns empty (no unintended symlinks).
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/planning/ || true` returns empty.
  - `git status --short` is empty after atomic commits.
- **Edge Cases:**
  - **Relative vs. absolute symlink:** Must use relative target `../../skills/planning` (never an absolute `/home/...` path) so clones remain portable.
  - **Global vs. repo-local installs:** Verify `check_plan_index.py --root .` operates on the caller's working directory (`.`), not the script's own parent directory.
  - **Live edit blast radius:** Because `.agents/skills/planning` resolves directly to `skills/planning`, unfinished edits to `skills/planning/SKILL.md` immediately affect repo-local planning behavior.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md`, `README.md`, and `docs/skill-review.md` are consistently synced with zero contradicting "never symlink" statements prior to archival.
