# 🧭 P04 — Reuse Planning Skill from `supernature-skills`

## 1. 🎯 Objective & Scope

- **Problem:** `from-scratch-skills` currently uses the `supernature-skills` `planning` skill only as a repo-local runtime skill in `.agents/skills/planning/`, and does not yet expose a reusable product `planning` skill under `skills/planning/` as part of its core planning and governance offering.
- **Goals:**
  - Reuse the `planning` skill from `supernature-skills` (`skills/planning/SKILL.md`, `scripts/check_plan_index.py`, and optionally `tests/test_check_plan_index.py`) as a product skill under `skills/planning/`.
  - Preserve the strict boundary between product skills under development (`skills/`) and repo-local runtime skills (`.agents/skills/`).
  - Ensure the reused skill and its deterministic index-check script are self-contained, verified offline, and free of source-repo coupling or personal path leaks.
- **Boundaries & Non-Goals:**
  - Do not symlink `skills/planning/` into `.agents/skills/planning/`.
  - Do not redesign the core `.planning/` stateless lifecycle or 4-section Plan format unless explicitly decided during Open Design Decision 3.
  - Do not pull other skills from `supernature-skills` in this Plan.
- **Open Design Decisions:**
  1. **Reuse & Ownership Model:** Confirm whether `skills/planning/` becomes an independent fork maintained in `from-scratch-skills` or stays synced with upstream `supernature-skills` (and whether provenance/attribution should be noted).
  2. **Included Assets:** Confirm whether to import `tests/test_check_plan_index.py` alongside `SKILL.md` and `scripts/check_plan_index.py` for offline `unittest` verification.
  3. **Verbatim Port vs. Adaptation:** Confirm whether to port `SKILL.md` verbatim from `supernature-skills` or adapt it for `from-scratch-skills` (e.g., script invocation path, standalone wording, or boundary alignment with `agentic-sdlc` and future governance skills).
  4. **Repo-Local Runtime Promotion Policy:** Confirm whether `.agents/skills/planning/` remains a manually promoted snapshot decoupled from `skills/planning/`.

---

## 2. 🧭 Architecture & Target Files

- **Source Inputs (read-only, sibling `supernature-skills` repo):**
  - `skills/planning/SKILL.md`
  - `skills/planning/scripts/check_plan_index.py`
  - `skills/planning/tests/test_check_plan_index.py`
- **Target Files:**
  - `skills/planning/SKILL.md` — product `planning` skill definition.
  - `skills/planning/scripts/check_plan_index.py` — deterministic `.planning/index.md` parity and statelessness checker (`chmod +x`).
  - Optional (per Open Design Decision 2): `skills/planning/tests/test_check_plan_index.py` — offline unit tests for `check_plan_index.py`.
- **Affected Documentation:**
  - `AGENTS.md` — document the `skills/` vs. `.agents/skills/` boundary if not already added by `P01`.
  - `README.md` — register `skills/planning/SKILL.md` if `README.md` exists; otherwise record `No documentation affected` with rationale prior to archival.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–4 with the user before copying or editing any product skill files.
2. Port `SKILL.md`, `scripts/check_plan_index.py` (`chmod +x`), and (if confirmed) `tests/test_check_plan_index.py` from `supernature-skills/skills/planning/` into `skills/planning/`, applying any agreed adaptations from Decision 3.
3. Run all Section 4 verification checks (`check_plan_index.py --help`, `check_plan_index.py --root .`, offline `unittest` suite if included, YAML frontmatter check, leak check, and symlink boundary check).
4. Doc-Sync: update `AGENTS.md` (and `README.md` if present) using SSoT links, or record `No documentation affected` with rationale.
5. Commit implementation atomically (`feat(skills): reuse planning skill from supernature-skills (P04)`).
6. Archive `.planning/P04-reuse-supernature-planning-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P04 reuse planning skill from supernature-skills`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `python3 skills/planning/scripts/check_plan_index.py --help` exits `0`.
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - If tests are included: `python3 -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` with all tests passing.
  - Confirm zero personal/source-repo leaks: `grep -rnE '/home/|psytrap|supernature' skills/planning/ || true` (excluding any intentional provenance note if approved in Decision 1).
  - Confirm `.agents/skills/planning` is not a symlink (`test ! -L .agents/skills/planning`).
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (exits `0`) and confirm clean working tree (`git status --short` empty).
- **Edge Cases:**
  - **Script invocation path in downstream repos:** Verify `SKILL.md` documents a script path that works when adopted into downstream repositories (not broken by repo-specific layout assumptions).
  - **Runtime vs. product drift:** Unfinished edits in `skills/planning/` must never affect active agent behavior via `.agents/skills/planning/`.
  - **Missing `.planning/` directory:** Verify `check_plan_index.py --allow-missing-planning` exits `0` cleanly in repos that have not initialized `.planning/`.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md` (and `README.md` if present) is synced with valid relative links—or `No documentation affected` is explicitly recorded with rationale—prior to archival.
