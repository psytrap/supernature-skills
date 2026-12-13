# 🧭 P08 — Fix Downstream Script Path & Forward `.agents/skills/planning/` to `skills/planning/`

## 1. 🎯 Objective & Scope

- **Problem:** `skills/planning/SKILL.md:32` hardcodes `python3 skills/planning/scripts/check_plan_index.py --root . --allow-missing-planning`, breaking downstream installs (e.g., `.agents/skills/planning/`, `.claude/skills/planning/`, or user-global skill directories). In addition, `.agents/skills/planning/` currently duplicates `skills/planning/SKILL.md` and `scripts/check_plan_index.py`, causing drift (`Architecture & Target Files` vs. `Design & Target Files`).
- **Goals:**
  - Replace the hardcoded catalog path in `skills/planning/SKILL.md:32` with a skill-directory relative invocation (`python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning`, resolving `scripts/check_plan_index.py` relative to the installed `planning` skill directory).
  - Replace the duplicated `.agents/skills/planning/` rules and script with a **thin Markdown forwarding shim** at `.agents/skills/planning/SKILL.md` (valid YAML frontmatter shadowing any global `planning` skill, forwarding directly to `skills/planning/SKILL.md` and `skills/planning/scripts/check_plan_index.py`) and delete `.agents/skills/planning/scripts/check_plan_index.py` — zero duplication and zero symlinks.
  - Keep `skills/planning/scripts/check_plan_index.py` and its offline unit test suite working from any working directory (`--root .`).
- **Boundaries & Non-Goals:**
  - Never symlink `skills/` into `.agents/skills/` (preserve the no-symlink isolation rule in `AGENTS.md` and `docs/skill-review.md`).
  - Do not change the CLI flags or validation semantics of `check_plan_index.py`.
  - Do not add shims for other product skills (`agentic-sdlc`, `agentic-baseline`).
- **Open Design Decisions:** None (all decisions resolved).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `skills/planning/SKILL.md` (line 32)
  - `skills/planning/scripts/check_plan_index.py`
  - `AGENTS.md`, `README.md`, `docs/skill-review.md`
- **Target Files:**
  - `skills/planning/SKILL.md` — update line 32 to the portable skill-directory relative `check_plan_index.py` invocation.
  - `.agents/skills/planning/SKILL.md` — convert from duplicated rules to a thin forwarding shim (YAML frontmatter `name: planning` + `description` + pointer to `skills/planning/SKILL.md` and `skills/planning/scripts/check_plan_index.py`).
  - `.agents/skills/planning/scripts/check_plan_index.py` — delete duplicate script (`git rm`).
  - `.planning/P02-evaluate-sdlc-doc-manifest.md` and `.planning/P03-evaluate-governance-concepts.md` — update verification command references from `.agents/skills/planning/scripts/check_plan_index.py` to `skills/planning/scripts/check_plan_index.py`.
- **Affected Documentation:**
  - `AGENTS.md` — note that `.agents/skills/planning/SKILL.md` is a thin forwarding shim to `skills/planning/SKILL.md` (zero duplication, never symlinked).
  - `README.md` — update `.agents/skills/` description under `## 📂 Repository Structure` to reflect the thin forwarding shim for `planning` (never symlinked).
  - `docs/skill-review.md` — no changes required (the no-symlink invariant and `find .agents/skills -type l || true` check remain intact).

---

## 3. 🛠️ Implementation Steps

1. Update `skills/planning/SKILL.md:32` to the portable skill-directory relative `check_plan_index.py` invocation (`python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning`).
2. Replace `.agents/skills/planning/SKILL.md` with a thin forwarding shim (valid `name: planning` YAML frontmatter + pointer to `skills/planning/SKILL.md` and `skills/planning/scripts/check_plan_index.py`) and remove `.agents/skills/planning/scripts/check_plan_index.py` via `git rm`.
3. Update stale `.agents/skills/planning/scripts/check_plan_index.py` command references in `.planning/P02-evaluate-sdlc-doc-manifest.md` and `.planning/P03-evaluate-governance-concepts.md` to `skills/planning/scripts/check_plan_index.py`.
4. Doc-Sync: update `AGENTS.md` and `README.md` to document the thin forwarding shim while preserving the no-symlink rule.
5. Run all Section 4 verification checks (`find .agents/skills -type l || true` empty, `skills/planning/scripts/check_plan_index.py --root .` exits `0`, offline `unittest` suite passes, leak checks clean).
6. Commit implementation atomically (`fix(skills): make planning script path portable and forward via shim (P08)`).
7. Archive `.planning/P08-fix-planning-skill-script-path.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P08 fix planning skill script path`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `find .agents/skills -type l || true` returns empty (zero symlinks).
  - `test ! -e .agents/skills/planning/scripts/check_plan_index.py` exits `0` (zero duplicate script).
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` (all tests pass).
  - `grep -rn '.agents/skills/planning/scripts/check_plan_index.py' . --exclude-dir=.git --exclude-dir=archive || true` returns empty.
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/planning/ || true` returns empty.
  - `git status --short` is empty after atomic commits.
- **Edge Cases:**
  - **Global skill shadowing:** Keeping `.agents/skills/planning/SKILL.md` as a real file with `name: planning` YAML frontmatter ensures harnesses still shadow any global `planning` skill without symlinks.
  - **Global vs. repo-local installs:** Verify `check_plan_index.py --root .` operates on the caller's working directory (`.`), not the script's own parent directory.
  - **Live edit awareness:** Because `.agents/skills/planning/SKILL.md` forwards directly to `skills/planning/SKILL.md`, edits to `skills/planning/SKILL.md` take effect immediately in this repository.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md` and `README.md` accurately describe the thin forwarding shim and `docs/skill-review.md` checks remain green prior to archival.
