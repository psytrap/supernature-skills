# 🧭 P07 — Add Simple Portable Cold-Session Pickup

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Enable frictionless cold-session pickup across new conversations using `100%` portable plain Markdown — supporting both bare `/from-scratch` slash invocation and minimal natural prompts (`"continue"`, `"what's next?"`, `"status"`) backed by persisted state in the project's existing tracking SSoT.
- **Cut-Line (Out of Scope):** No harness-specific `hooks.json` or startup scripts; no separate `STATE.md` or `progress.txt` file that duplicates `.planning/`, `PLAN.md`, or external trackers.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Three Minimal Moving Parts:**
  1. **Trigger & Bare-Invocation Route ([SKILL.md](../skills/from-scratch/SKILL.md) + `1:1` [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) shim):**
     - Include resuming work or asking `"what's next?"` in YAML `description` (`Use when ...`).
     - Add a **Cold-Session Pickup / Bare Invocation** rule in Layer 2: when invoked without a specific change request (bare `/from-scratch`, `"continue"`, `"what's next?"`, `"status"`), route unframed repos straight to `initiate.md`; for framed repos, read `AGENTS.md`, the repo's tracking SSoT, and `git status`, print a compact 3-line **Status & Next-Step Brief** (working-tree state, open plans or next persisted increment, recommended next move), and pause for confirmation.
  2. **Persist Shift-Handover State in Existing Tracking SSoT ([initiate.md](../skills/from-scratch/references/initiate.md) & [iterate.md](../skills/from-scratch/references/iterate.md)):**
     - `initiate.md` Stage 3 (coordinated with `P06`): when initial increments are confirmed rather than deferred, persist them into the chosen tracking SSoT (`PLAN.md`, `.planning/`, or external tracker — never chat-only), record the tracking SSoT pointer in `AGENTS.md`, and end with a 1-line resume cue (`/from-scratch` or `"what's next?"`).
     - `iterate.md` Step 1 & Step 4: Step 1 picks up the next persisted open plan/increment (or frames the first increment if deferred) when no specific task is named; Step 4 leaves tracking SSoT + git tree clean for the next cold session.
  3. **Repo Dogfood & Usage Hint ([README.md](../README.md), coordinated with `P01` [AGENTS.md](../AGENTS.md)):**
     - Note `/from-scratch` (or `"what's next?"`) cold-session pickup in `README.md` (and include the 1-line `.planning/README.md` pickup rule in `AGENTS.md` alongside `P01`).
- **Trade-Off:** Reusing the project's single chosen tracking SSoT + `/from-scratch` slash/natural routing delivers 2-keystroke resume with zero extra files, zero token overhead, and zero lock-in to one IDE or harness.

## 📋 3. Ordered Atomic Steps

1. Update [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (frontmatter `description` + Layer 2 Cold-Session Pickup / Bare Invocation bullet) and sync [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) frontmatter `1:1`.
2. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) Stage 3 (persist non-deferred increments to tracking SSoT + 1-line resume cue, coordinated with `P06`) and [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) Step 1 & Step 4.
3. Sync [README.md](../README.md) (1-line usage note on invoking `/from-scratch` or `"what's next?"` to start or resume) and ensure [AGENTS.md](../AGENTS.md) includes the `.planning/README.md` cold-pickup line (coordinated with `P01`).
4. Close `P07`: delete `.planning/P07-simple-cold-session-pickup.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; confirms `1:1` shim frontmatter parity, all line budgets `<= 75`/`90`/`100`, and all unit tests passing)
  - `wc -l skills/from-scratch/SKILL.md skills/from-scratch/references/*.md AGENTS.md README.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md), `skills/from-scratch/references/{initiate,iterate}.md`, [README.md](../README.md), [AGENTS.md](../AGENTS.md), [.planning/README.md](./README.md).
