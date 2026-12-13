# 🧭 P05 — Create Agentic Best-Practices Skill

## 1. 🎯 Objective & Scope

- **Problem:** Both `execution-hygiene` (session habits: atomic writes, incremental checks, minimal narration, step tracking, subagent summary caps, advisory compaction/model-fit cues) and `project-contract` (`AGENTS.md` / `CLAUDE.md` layout, SSoT hierarchy, hard invariants, canonical verification commands) are agentic-coding best practices. Packaging `execution-hygiene` alone as an on-demand skill causes trigger mismatches during live coding, while splitting the two introduces unnecessary skill sprawl.
- **Goals:**
  - Author a single, standalone best-practices skill under `skills/<confirmed-name>/SKILL.md` merging `project-contract` and `execution-hygiene` under one clear primary mode (defaulting to **Bootstrap & Audit** per Open Design Decision 2):
    - **Repository Contract Baseline:** `AGENTS.md` (plus optional `docs/AGENTS.md` / `CLAUDE.md` forwarding shim), ordered Source of Truth (SSoT) hierarchy, hard invariants (non-destructive defaults, epistemic honesty, offline deterministic test baseline, no secrets/personal paths), canonical verification commands, and optional glossary/scratch-directory hygiene.
    - **Standing Session Hygiene Rules:** Compact rule blocks ready to install into `AGENTS.md` or global user rules covering atomic writes, incremental narrow verification checks, minimal narration/clean resume, `3+` step progress tracking, subagent summary caps, and optional advisory compaction/model-fit cues.
  - Keep the skill self-contained with zero hard coupling to `.planning/` or sibling skills.
- **Boundaries & Non-Goals:**
  - Do not create a muddy dual-purpose trigger that fires on both routine coding turns and `AGENTS.md` scaffolding (lock one primary mode via Open Design Decision 2).
  - Do not duplicate plan-lifecycle mechanics (`skills/planning/`) or SDLC documentation mandates (`skills/agentic-sdlc/`).
  - Do not symlink `skills/<confirmed-name>/` into `.agents/skills/`.
- **Open Design Decisions:**
  1. **Skill Name & Path:** Confirm kebab-case directory and frontmatter name under `skills/<name>/SKILL.md` (e.g., `agentic-best-practices`, `best-practices`, or `coding-best-practices`).
  2. **Primary Operating Mode:** Confirm **Mode 1 — Bootstrap & Audit** *(recommended: triggers on repo setup/audit and installs both repo contract and standing session-hygiene rules into `AGENTS.md` / global rules)* vs. **Mode 2 — Standing Best-Practices Skill** *(drops `AGENTS.md`/`CLAUDE.md` scaffolding and keeps only active invariants + session habits)*.
  3. **Harness Portability & Optional Cues:** Confirm keeping rules strictly harness-agnostic (generic phrasing instead of tool-specific names like `update_steps`/`update_focus` or `/clear`/`/compact`, or keeping them only as optional examples) and whether advisory compaction / model-fit cues stay in v1.

---

## 2. 🧭 Design & Target Files

- **Reference Inputs (read-only):**
  - `CONCEPT.md` (`supernature-skills` reference entries for `execution-hygiene` and `project-contract`)
  - Sibling `supernature-skills/skills/execution-hygiene/SKILL.md` and `supernature-skills/skills/project-contract/SKILL.md`
- **Target Files:**
  - `skills/<confirmed-name>/SKILL.md` — merged best-practices skill definition (YAML frontmatter `name` + single-mode trigger `description`, repo contract baseline, and standing session-hygiene rules).
- **Affected Documentation:**
  - `README.md` — register `skills/<confirmed-name>/SKILL.md` in `## 🧩 Skills`.
  - `CONCEPT.md` — update the `execution-hygiene` and `project-contract` notes in the `supernature-skills` reference table once adopted.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–3 with the user before writing any skill files.
2. Create `skills/<confirmed-name>/SKILL.md` merging the agreed repository-contract and session-hygiene best practices under the confirmed operating mode, with zero `.planning/` coupling.
3. Run all Section 4 verification checks (YAML frontmatter, single clear trigger mode, leak/coupling grep, product-vs-runtime isolation, plan index check).
4. Doc-Sync: register `skills/<confirmed-name>/SKILL.md` in `README.md` (`## 🧩 Skills`) and update `CONCEPT.md`.
5. Commit implementation atomically (`feat(skills): add <confirmed-name> skill (P05)`).
6. Archive `.planning/P05-create-best-practices-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P05 create best-practices skill`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Validate YAML frontmatter (`name` matches directory, single-mode trigger `description`) in `skills/<confirmed-name>/SKILL.md`.
  - Confirm zero hard `.planning/` coupling or personal/source-repo leaks: `grep -rnE '\.planning/|/home/|psytrap|supernature' skills/<confirmed-name>/ || true` (must return empty).
  - Confirm product-vs-runtime isolation: `test ! -e .agents/skills/<confirmed-name>` exits `0`.
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Single trigger focus:** Trigger description must not conflate routine coding turns with repo-contract scaffolding.
  - **Always-on token budget:** Generated `AGENTS.md` / standing rule blocks must stay compact (e.g., `<= 150` lines total for root `AGENTS.md`) to prevent instruction dilution.
  - **User-owned session controls:** Any compaction, clearing, or model-switch cues must remain strictly advisory—never auto-executed by the agent.
  - **Cross-harness portability:** Must remain usable in harnesses without native step-tracking tools, `CLAUDE.md`, or `/compact` slash commands.
- **Mandatory Doc-Sync Check:** Verify `README.md` (`## 🧩 Skills`) and `CONCEPT.md` reflect `skills/<confirmed-name>/SKILL.md` with valid relative links before archival.
