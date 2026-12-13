# 🧭 P09 — Rework `skills/planning/` Skill & Trim `AGENTS.md` Duplication

## 1. 🎯 Objective & Scope

- **Problem:** `skills/planning/SKILL.md` was ported largely verbatim from `supernature-skills` (`P04`) and still carries inherited assumptions (`vertical slice` mapping, external `GSD` link, multi-agent `Pre-Dispatch Sizing` / model-tier delegation rules, and an unused `Active Plans` vs. `Pending Plans` split in a separate `.planning/index.md`). Meanwhile, `AGENTS.md` (lines 7–11) duplicates five full bullets of planning rules already owned by `skills/planning/SKILL.md`, violating SSoT and wasting always-on prompt tokens.
- **Goals:**
  - Rework `skills/planning/SKILL.md` into a clean, from-scratch, harness-agnostic planning skill aligned with `docs/skill-review.md` (Goal & Layer Alignment, hard invariants, and soft targets), stripping the three inherited leftovers (`1 vertical slice -> 1 Plan`, external `GSD` link, and `Pre-Dispatch Sizing` subagent/model-tier rules).
  - Ditch `.planning/index.md` and move the plan index directly into `.planning/README.md` as a **single flat list of open plans** (dropping the `Active Plans` / `Pending Plans` split while keeping `.planning/P<NN>-<slug>.md`, the 4-section Plan format, and ISO week archival `.planning/archive/<YYYY>-W<NN>/`).
  - Update `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/test_check_plan_index.py` to validate `.planning/README.md` (1:1 parity, zero archive links, zero `Status:`/`Progress:` metadata).
  - Add a compact `## 🔗 Minimal AGENTS.md Trigger` section inside `skills/planning/SKILL.md` specifying the exact `1–2` line always-on trigger adopting repositories must state in `AGENTS.md` (invoke `planning` before multi-file/architectural edits; never implement a Plan without an explicit user trigger).
  - Sync `.agents/skills/planning/SKILL.md` frontmatter `description` and trim `AGENTS.md` lines 5–11 down to that minimal `1–2` line trigger gate pointing to `skills/planning/SKILL.md`.
  - Validate the reworked `skills/planning/SKILL.md` and trimmed 2-line `AGENTS.md` trigger via a **Baseline-vs-Skill Dry Run** (`docs/skill-review.md` §3) in isolated subagents, reporting A/B findings to chat prior to archival.
- **Boundaries & Non-Goals:**
  - Do not merge `agentic-sdlc` or `agentic-baseline` concerns into `skills/planning/`.
  - Do not remove the thin forwarding shim at `.agents/skills/planning/SKILL.md` or introduce symlinks.
  - Do not modify archived plans under `.planning/archive/`.
- **Open Design Decisions:** None (all decisions resolved).

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `skills/planning/SKILL.md`
  - `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/test_check_plan_index.py`
  - `AGENTS.md`, `README.md`, `docs/skill-review.md`, `CONCEPT.md`
- **Target Files:**
  - `skills/planning/SKILL.md` — reworked, lean, from-scratch planning skill definition referencing `.planning/README.md` (flat plan index).
  - `skills/planning/scripts/check_plan_index.py` — check `.planning/README.md` instead of `.planning/index.md` (optional `--index-file` default `README.md`).
  - `skills/planning/tests/test_check_plan_index.py` — update fixtures and assertions for `.planning/README.md`.
  - `.agents/skills/planning/SKILL.md` — sync YAML frontmatter `description` (remove `pre-dispatch execution sizing`, update `.planning/index.md` -> `.planning/README.md`).
  - `.planning/README.md` (moved from `.planning/index.md` via `git mv`) — single flat plan index with zero `Active Plans` / `Pending Plans` split.
  - `.planning/P02-evaluate-sdlc-doc-manifest.md` and `.planning/P03-evaluate-governance-concepts.md` — update archival step references from `.planning/index.md` to `.planning/README.md`.
  - `AGENTS.md` — trim duplicated planning bullets (lines 7–11) to a concise always-on trigger gate referencing `skills/planning/SKILL.md`.
- **Affected Documentation:**
  - `AGENTS.md` — updated directly to remove planning rule duplication.
  - `README.md` — update `planning` row summary and `.planning/README.md` link under `## 📂 Repository Structure`.
  - `docs/skill-review.md` — verify `Skill Boundary & SSoT Ownership` entry for `planning` stays accurate.
  - `CONCEPT.md` — update `planning` row in the `supernature-skills` reference table to reflect the from-scratch rework (`P09`).

---

## 3. 🛠️ Implementation Steps

1. Rework `skills/planning/SKILL.md` (stripping the 3 inherited leftovers, switching to flat `.planning/README.md`, and adding `## 🔗 Minimal AGENTS.md Trigger` specifying what adopting repos must state in `AGENTS.md`) and sync `.agents/skills/planning/SKILL.md` frontmatter `description`.
2. Update `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/test_check_plan_index.py` to validate `.planning/README.md` (1:1 parity, zero archive links, zero status metadata).
3. Migrate this repository's index: `git mv .planning/index.md .planning/README.md`, simplify it to a single flat plan index, and update `.planning/index.md` references in `P02` and `P03` to `.planning/README.md`.
4. Trim `AGENTS.md` lines 5–11 to the minimal always-on trigger gate referencing `skills/planning/SKILL.md`, and Doc-Sync `README.md`, `docs/skill-review.md`, and `CONCEPT.md`.
5. Run all Section 4 verification checks (`docs/skill-review.md` shell checks, `check_plan_index.py`, offline `unittest` suite, stale `index.md` grep) and execute the Baseline-vs-Skill Dry Run in isolated subagents (reporting A/B findings to chat; tighten skill/trigger wording if any compliance gap appears).
6. Commit implementation atomically (`refactor(skills): rework planning skill to flat README index and trim AGENTS.md (P09)`).
7. Archive `.planning/P09-rework-planning-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/README.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P09 rework planning skill`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - `wc -lw skills/planning/SKILL.md`
  - `python3 skills/planning/scripts/check_plan_index.py --help` exits `0`.
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'` exits `0` (all tests pass).
  - `test ! -e .planning/index.md && test -f .planning/README.md` exits `0`.
  - `grep -rn '\.planning/index\.md' . --exclude-dir=.git --exclude-dir=archive || true` returns empty (excluding `P09` before archival).
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/planning/ || true` returns empty.
  - `find .agents/skills -type l || true` returns empty.
  - `git status --short` is empty after atomic commits.
- **Edge Cases:**
  - **Always-on trigger reliability:** Trimming `AGENTS.md` must keep both always-on guardrails visible before `planning` is loaded: (1) create a Plan before multi-file/architectural edits, and (2) never implement a Plan without an explicit user trigger.
  - **Single flat index in `.planning/README.md`:** Verify `check_plan_index.py` ignores non-plan prose/links in `.planning/README.md` while strictly enforcing 1:1 parity on `P<NN>-*.md` links and forbidding archive links.
  - **Existing pending plans:** Ensure `.planning/P02*` and `.planning/P03*` pass `check_plan_index.py` cleanly after migrating from `index.md` to `README.md`.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md`, `README.md`, `docs/skill-review.md`, and `CONCEPT.md` are synced with valid relative links prior to archival.
