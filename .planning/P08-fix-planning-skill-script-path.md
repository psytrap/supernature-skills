# 🧭 P08 — Fix Downstream Script Path in `skills/planning/SKILL.md`

## 1. 🎯 Objective & Scope

- **Problem:** `skills/planning/SKILL.md:32` hardcodes `python3 skills/planning/scripts/check_plan_index.py --root . --allow-missing-planning`. That path works only inside the skill catalog repository itself and breaks when `planning` is installed into downstream repositories (e.g., `.agents/skills/planning/`, `.claude/skills/planning/`, or user-global skill directories) unless patched manually per copy.
- **Goals:**
  - Replace the hardcoded catalog path in `skills/planning/SKILL.md:32` with a portable invocation pointing to `scripts/check_plan_index.py` relative to the skill's installed directory.
  - Keep `skills/planning/scripts/check_plan_index.py` and its offline unit test suite working from any current working directory (`--root .`).
- **Boundaries & Non-Goals:**
  - Do not change the CLI flags or validation semantics of `check_plan_index.py`.
  - Do not alter repository-local verification commands in `README.md` or `docs/skill-review.md` (those intentionally target this repo's `skills/planning/scripts/check_plan_index.py`).
  - Do not symlink `skills/planning/` into `.agents/skills/planning/`.
- **Open Design Decisions:**
  1. **Portable Script Invocation Style:**
     - **Option A — Skill-Directory Relative Reference** *(recommended)*: `python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning` (explicitly noting `scripts/check_plan_index.py` relative to the installed `planning` skill directory, matching Agent Skills portability across repo-local and global installs).
     - **Option B — `.agents/skills/` Default**: `python3 .agents/skills/planning/scripts/check_plan_index.py --root . --allow-missing-planning` (works for `.agents/skills/` repo-local installs, but breaks on global or non-`.agents/` installs).
  2. **Repo-Local Runtime Promotion:** Confirm whether `P08` only updates `skills/planning/SKILL.md` or also promotes the updated `skills/planning/SKILL.md` (including `## 2. 🧭 Design & Target Files`) into `.agents/skills/planning/SKILL.md`.

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `skills/planning/SKILL.md` (line 32)
  - `skills/planning/scripts/check_plan_index.py`
  - `docs/skill-review.md` (Harness Portability invariant)
- **Target Files:**
  - `skills/planning/SKILL.md` — update line 32 to the confirmed portable `check_plan_index.py` invocation.
  - Optional (per Open Design Decision 2): `.agents/skills/planning/SKILL.md` — promote updated snapshot if requested.
- **Affected Documentation:** `No documentation affected` (rationale: `README.md` and `docs/skill-review.md` run checks against this repository's own `skills/planning/scripts/check_plan_index.py` path and remain accurate).

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–2 with the user.
2. Update `skills/planning/SKILL.md:32` with the confirmed portable `check_plan_index.py` reference (and promote to `.agents/skills/planning/SKILL.md` only if selected in Decision 2).
3. Run all Section 4 verification checks (including executing `check_plan_index.py` via its skill-relative path, offline `unittest` suite, and `docs/skill-review.md` shell checks).
4. Doc-Sync check: confirm `No documentation affected` still holds before archival.
5. Commit implementation atomically (`fix(skills): make planning check_plan_index script path portable (P08)`).
6. Archive `.planning/P08-fix-planning-skill-script-path.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P08 fix planning skill script path`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` (all tests pass).
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/planning/ || true` returns empty.
  - `git status --short` is empty after atomic commits.
- **Edge Cases:**
  - **Global vs. repo-local installs:** Verify `check_plan_index.py --root .` operates on the caller's working directory (`.`), not the script's own parent directory, so invoking from a global skill path checks the target repo cleanly.
  - **Missing `.planning/` directory:** Confirm `--allow-missing-planning` exits `0` with `SKIP` when invoked from a repo without `.planning/`.
- **Mandatory Doc-Sync Check:** Confirm `No documentation affected` rationale remains valid prior to archival.
