# 🗺️ P10 — Add Optional Roadmapping to `from-scratch-planning` Skill

## Context

- **Problem:** `skills/from-scratch-planning/SKILL.md` governs tactical, execution-ready Plans (`.planning/P<NN>-<slug>.md`) indexed in a flat `.planning/README.md`, with no structured opt-in mechanism for longer-horizon sequencing, milestones or horizon buckets, cross-plan dependencies, or un-planned backlog themes.
- **Scope:** Add a strictly opt-in, lightweight roadmapping capability to `skills/from-scratch-planning/` (plus `.agents/skills/from-scratch-planning/SKILL.md` frontmatter sync, a coexistence regression test in `skills/from-scratch-planning/tests/test_check_plan_index.py`, and Doc-Sync across affected docs).
- **Non-Goals:**
  - Do not make roadmapping mandatory for small repositories.
  - Do not reintroduce `Active Plans` / `Pending Plans` splits in `.planning/README.md`.
  - Do not permit `Status:` or `Progress:` metadata inside open `P<NN>` Plans.
  - Do not introduce speculative multi-phase ceremony or merge `from-scratch-sdlc` / `from-scratch-baseline` concerns into `skills/from-scratch-planning/`.
- **Codebase Anchors:**
  - `skills/from-scratch-planning/SKILL.md` (currently 68 lines / 575 words)
  - `.agents/skills/from-scratch-planning/SKILL.md`
  - `skills/from-scratch-planning/scripts/check_plan_index.py`
  - `skills/from-scratch-planning/tests/test_check_plan_index.py`
  - `docs/skill-review.md`, `README.md`, `CONCEPT.md`, `AGENTS.md`

## Technical Plan & Constraints

### Recommended Baseline Design

- **Opt-In Artifact (`.planning/ROADMAP.md`):** Keep roadmapping strictly optional and co-located in `.planning/ROADMAP.md` rather than embedding milestones inside `.planning/README.md`. `check_plan_index.py` enforces strict 1:1 parity on `P<NN>-*.md` links and forbids duplicate or archive links in `.planning/README.md`; keeping `ROADMAP.md` separate avoids false positives while still allowing an optional pointer link (`[ROADMAP.md](./ROADMAP.md)`) in `.planning/README.md` (ignored by `INDEX_LINK_RE`).
- **Lightweight Structure:** Use horizon buckets (`Now` / `Next` / `Later`) or ordered Milestone blocks with outcome/goal, coarse dependencies, and optional bare Plan IDs (e.g., `` `P02` ``) rather than fragile relative file links that break when Plans move into `.planning/archive/<YYYY>-W<NN>/`.
- **Stateless & Human-Gate Invariants:** Enabling roadmapping and choosing granularity require human-in-the-loop confirmation (`docs/skill-review.md` §2). Open `P<NN>` Plans remain strictly stateless, and creating or updating a roadmap never authorizes Plan execution. When a repository enables `.planning/ROADMAP.md`, include it in the Mandatory Doc-Sync (DoD) check upon Plan completion or archival.
- **Token Economy (`docs/skill-review.md` §2):** Keep `skills/from-scratch-planning/SKILL.md` compact with a concise `## 🗺️ Optional Roadmapping` subsection, optionally offloading an example template to `skills/from-scratch-planning/references/roadmapping.md` if prose would inflate `SKILL.md`.
- **Trigger & `AGENTS.md`:** Keep the 2-line minimal trigger gate in `AGENTS.md` unchanged; update YAML frontmatter `description` in `skills/from-scratch-planning/SKILL.md` and `.agents/skills/from-scratch-planning/SKILL.md` so roadmap creation and maintenance trigger `from-scratch-planning` cleanly without diluting Plan lifecycle triggers.
- **Script Compatibility:** `check_plan_index.py` (`find_plans()`) ignores `ROADMAP.md` because `PLAN_FILENAME_RE` matches only `^P\d+-.+\.md$`. Add a regression test verifying `.planning/ROADMAP.md` plus a pointer link in `.planning/README.md` pass cleanly.

### Open Design Decisions (Confirm Before Execution)

1. **Roadmap File Path:** Default `.planning/ROADMAP.md` vs. repository-root `ROADMAP.md` / `docs/roadmap.md` (or configurable path defaulting to `.planning/ROADMAP.md`).
2. **Structure Style:** Horizon buckets (`Now` / `Next` / `Later`) vs. numbered Milestones (`M1`, `M2`, ...) vs. letting the user choose per project during opt-in.
3. **Plan References in Roadmap:** Bare Plan IDs (`` `P02` ``, archive-proof) vs. clickable relative links (requiring link updates on archival).
4. **Deterministic Linting:** Coexistence unit test only (recommended lightweight default) vs. adding an opt-in `--check-roadmap` flag in `check_plan_index.py`.
5. **Progressive Disclosure:** Inline compact subsection inside `skills/from-scratch-planning/SKILL.md` vs. a separate `skills/from-scratch-planning/references/roadmapping.md` template.

## Implementation Checklist

1. Finalize the 5 open design decisions above with the user before editing product files.
2. Update `skills/from-scratch-planning/SKILL.md` (frontmatter `description`, concise `## 🗺️ Optional Roadmapping` section, Doc-Sync note when `.planning/ROADMAP.md` exists, and optional `skills/from-scratch-planning/references/roadmapping.md` if selected) and sync `.agents/skills/from-scratch-planning/SKILL.md` frontmatter `description`.
3. Update `skills/from-scratch-planning/tests/test_check_plan_index.py` (and `skills/from-scratch-planning/scripts/check_plan_index.py` only if `--check-roadmap` is selected) to cover `.planning/ROADMAP.md` coexistence and pointer link in `.planning/README.md`.
4. Doc-Sync `README.md`, `docs/skill-review.md` (`Skill Boundary & SSoT Ownership` entry for `from-scratch-planning`), and `CONCEPT.md`.
5. Run all Section 4 deterministic checks plus a Baseline-vs-Skill Dry Run (`docs/skill-review.md` §3) covering both a roadmap request (trigger + opt-in + stateless invariant) and a near-miss small-repo task (confirm roadmapping is not forced).
6. Commit implementation and Doc-Sync atomically (`feat(skills): add optional roadmapping to planning skill (P10)`).
7. Archive `.planning/P10-add-roadmapping-option-to-planning-skill.md` via `git mv` into `.planning/archive/<YYYY>-W<NN>/`, remove its entry from `.planning/README.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P10 add roadmapping option to planning skill`).

## Verification & Doc-Sync

- **Verification Commands:**
  - `wc -lw skills/from-scratch-planning/SKILL.md`
  - `python3 skills/from-scratch-planning/scripts/check_plan_index.py --help` exits `0`.
  - `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
  - `python3 -B -m unittest discover -s skills/from-scratch-planning/tests -p 'test_*.py' -v` exits `0` (all tests pass).
  - `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/from-scratch-planning/ || true` returns empty.
  - `find .agents/skills -type l || true` returns empty.
  - Baseline-vs-Skill Dry Run (`docs/skill-review.md` §3) reported to chat.
- **Doc-Sync Targets:** `.agents/skills/from-scratch-planning/SKILL.md`, `README.md`, `docs/skill-review.md`, and `CONCEPT.md` (`AGENTS.md` unchanged unless scope explicitly expands).
