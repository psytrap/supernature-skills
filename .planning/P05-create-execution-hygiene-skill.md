# 🧭 P05 — Create Execution Hygiene Skill

## 1. 🎯 Objective & Scope

- **Problem:** Long or multi-file agentic coding sessions degrade through oversized edits, noisy narration, missing incremental checks, untracked multi-step work, bloated subagent summaries, and context saturation. `from-scratch-skills` currently lacks a standalone execution-hygiene skill covering session-level execution discipline.
- **Goals:**
  - Author a concise, standalone skill under `skills/execution-hygiene/SKILL.md` covering core session hygiene practices:
    - Atomic file writes and incremental verification checks after each unit.
    - Minimal narration and clean resume behavior on interruption.
    - Lightweight `3+` step progress tracking.
    - Subagent summary caps and advisory context-compaction / model-fit cues (subject to Open Design Decision 2).
  - Keep the skill self-contained with zero hard coupling to `.planning/` or sibling skills.
- **Boundaries & Non-Goals:**
  - Do not merge repository contract authoring (`project-contract` / `AGENTS.md` / `CLAUDE.md` rules) into this skill unless explicitly overridden via Open Design Decision 3.
  - Do not duplicate plan-lifecycle mechanics (`skills/planning/`) or SDLC documentation mandates (`skills/agentic-sdlc/`).
  - Do not symlink `skills/execution-hygiene/` into `.agents/skills/`.
- **Open Design Decisions:**
  1. **Port vs. From-Scratch Harness Portability:** Confirm whether to port/adapt `supernature-skills`'s `execution-hygiene` directly or rewrite it to stay strictly harness-agnostic (replacing tool-specific names such as `update_steps`/`update_focus` and `/clear`/`/compact` with generic mechanisms or optional examples).
  2. **Included Rule Set:** Confirm which rules to keep in v1 (atomic writes + incremental checks, minimal narration + resume, `3+` step tracking, subagent summary caps, advisory compaction cues, model-fit cues) and whether any should be dropped as over-prescriptive.
  3. **Separation from `project-contract`:** Confirm keeping `execution-hygiene` (continuous session behavior) separate from `project-contract` (infrequent `AGENTS.md` / `CLAUDE.md` authoring).

---

## 2. 🧭 Design & Target Files

- **Reference Input (read-only):**
  - `CONCEPT.md` (reference entry for `execution-hygiene`)
  - Sibling `supernature-skills/skills/execution-hygiene/SKILL.md` (if porting/adapting per Decision 1)
- **Target Files:**
  - `skills/execution-hygiene/SKILL.md` — session execution hygiene skill definition (YAML frontmatter `name` + trigger `description` and session discipline rules).
- **Affected Documentation:**
  - `README.md` — register `skills/execution-hygiene/SKILL.md` in `## 🧩 Skills`.
  - `CONCEPT.md` — update the `execution-hygiene` note in the `supernature-skills` reference table once adopted.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–3 with the user before writing any skill files.
2. Create `skills/execution-hygiene/SKILL.md` implementing the agreed rule set and harness-portability level with zero `.planning/` coupling.
3. Run all Section 4 verification checks (YAML frontmatter, leak/coupling grep, product-vs-runtime isolation, plan index check).
4. Doc-Sync: register `skills/execution-hygiene/SKILL.md` in `README.md` (`## 🧩 Skills`) and update the `execution-hygiene` row in `CONCEPT.md`.
5. Commit implementation atomically (`feat(skills): add execution-hygiene skill (P05)`).
6. Archive `.planning/P05-create-execution-hygiene-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P05 create execution-hygiene skill`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Validate YAML frontmatter (`name: execution-hygiene`, trigger-oriented `description`) in `skills/execution-hygiene/SKILL.md`.
  - Confirm zero hard `.planning/` coupling or personal/source-repo leaks: `grep -rnE '\.planning/|/home/|psytrap|supernature' skills/execution-hygiene/ || true` (must return empty).
  - Confirm product-vs-runtime isolation: `test ! -e .agents/skills/execution-hygiene` exits `0`.
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Trivial edits & Q&A:** `3+` step tracking and compaction advisories must stay dormant on single-turn lookups and minor edits.
  - **User-owned session controls:** Compaction, clearing, and model switches must remain strictly advisory—never auto-triggered by the agent.
  - **Cross-harness portability:** Rules must remain usable even in agent harnesses lacking native step-tracking tools or `/compact` slash commands.
- **Mandatory Doc-Sync Check:** Verify `README.md` (`## 🧩 Skills`) and `CONCEPT.md` reflect `skills/execution-hygiene/SKILL.md` with valid relative links before archival.
