# 🧭 P09 — Rework `skills/planning/` Skill & Trim `AGENTS.md` Duplication

## 1. 🎯 Objective & Scope

- **Problem:** `skills/planning/SKILL.md` was ported largely verbatim from `supernature-skills` (`P04`) and still carries inherited assumptions (`vertical slice` mapping, external `GSD` reference, and multi-agent `Pre-Dispatch Sizing` / model-tier delegation rules) that overlap execution hygiene or sit outside core planning. Meanwhile, `AGENTS.md` (lines 7–11) duplicates five full bullets of planning rules already owned by `skills/planning/SKILL.md`, violating SSoT and wasting always-on prompt tokens.
- **Goals:**
  - Rework `skills/planning/SKILL.md` into a clean, from-scratch, harness-agnostic planning skill aligned with `docs/skill-review.md` (Goal & Layer Alignment, hard invariants, and soft targets), stripping the three inherited `supernature-skills` leftovers (`1 vertical slice -> 1 Plan` note, external `GSD` link, and `Pre-Dispatch Sizing` subagent/model-tier rules) so it stays strictly scoped to plan creation, pacing, stateless tracking, Doc-Sync, and archival (and sync `.agents/skills/planning/SKILL.md` frontmatter `description`).
  - Trim `AGENTS.md` lines 7–11 down to a minimal `1–2` line always-on trigger gate pointing to `skills/planning/SKILL.md` (eliminating rule duplication while ensuring agents know when to invoke `planning` before mutating files).
  - Keep `scripts/check_plan_index.py` and its offline `unittest` suite aligned with the reworked skill.
- **Boundaries & Non-Goals:**
  - Do not merge `agentic-sdlc` or `agentic-baseline` concerns into `skills/planning/`.
  - Do not remove the thin forwarding shim at `.agents/skills/planning/SKILL.md` or introduce symlinks.
  - Do not modify archived plans under `.planning/archive/`.
- **Open Design Decisions:**
  1. **`AGENTS.md` Minimal Trigger Snippet:** Confirm adding a compact `1–2` line `AGENTS.md` trigger snippet inside `skills/planning/SKILL.md` for adopting repos and trimming this repo's `AGENTS.md` to match.
  2. **Format & Script Continuity:** Confirm keeping `.planning/P<NN>-<slug>.md`, 4-section format, `.planning/index.md` (`Active Plans` / `Pending Plans`), `archive/<YYYY>-W<NN>/`, and `scripts/check_plan_index.py` unchanged vs. revising any conventions.
  3. **Baseline-vs-Skill Dry Run:** Confirm running a dry run per `docs/skill-review.md` §3 on the reworked `planning` skill prior to archival.

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `skills/planning/SKILL.md`
  - `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/test_check_plan_index.py`
  - `AGENTS.md`
  - `docs/skill-review.md`
- **Target Files:**
  - `skills/planning/SKILL.md` — reworked, lean, from-scratch planning skill definition.
  - `.agents/skills/planning/SKILL.md` — sync YAML frontmatter `description` after removing `pre-dispatch execution sizing`.
  - `AGENTS.md` — trim duplicated planning bullets (lines 7–11) to a concise always-on trigger gate referencing `skills/planning/SKILL.md`.
  - Optional (only if Decision 2 changes plan/index conventions): `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/test_check_plan_index.py`.
- **Affected Documentation:**
  - `AGENTS.md` — updated directly to remove planning rule duplication.
  - `README.md` — verify `planning` row summary stays accurate (update if scope changes).
  - `docs/skill-review.md` — verify `Skill Boundary & SSoT Ownership` entry for `planning` stays accurate.
  - `CONCEPT.md` — update `planning` row in the `supernature-skills` reference table if reworked beyond the initial `P04` port.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–3 with the user before editing `skills/planning/` or `AGENTS.md`.
2. Rework `skills/planning/SKILL.md` (stripping the 3 inherited leftovers), sync `.agents/skills/planning/SKILL.md` frontmatter `description`, and update `scripts/` + `tests/` only if Decision 2 changes script/format contracts.
3. Trim `AGENTS.md` lines 7–11 to the minimal trigger gate referencing `skills/planning/SKILL.md` (preserving the `.agents/skills/planning/SKILL.md` shim and `Product vs. Runtime Skills Boundary`).
4. Run all Section 4 verification checks (`docs/skill-review.md` shell checks, `check_plan_index.py`, offline `unittest` suite, and dry run if selected in Decision 3).
5. Doc-Sync: verify and update `README.md`, `docs/skill-review.md`, and `CONCEPT.md` where affected.
6. Commit implementation atomically (`refactor(skills): rework planning skill and deduplicate AGENTS.md (P09)`).
7. Archive `.planning/P09-rework-planning-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P09 rework planning skill`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `wc -lw skills/planning/SKILL.md`
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` (all tests pass).
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/planning/ || true` returns empty.
  - `find .agents/skills -type l || true` returns empty.
  - `git status --short` is empty after atomic commits.
- **Edge Cases:**
  - **Always-on trigger reliability:** Trimming `AGENTS.md` must still keep the two critical always-on guardrails visible before `planning` is loaded: (1) create a Plan before multi-file/architectural edits, and (2) never implement a Plan without an explicit user trigger.
  - **Thin shim compatibility:** Verify `.agents/skills/planning/SKILL.md` frontmatter and pointer remain consistent with reworked `skills/planning/SKILL.md`.
  - **Existing pending plans:** Ensure `.planning/P02*` and `.planning/P03*` remain valid under `check_plan_index.py`.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md`, `README.md`, `docs/skill-review.md`, and `CONCEPT.md` are synced with valid relative links prior to archival.
