# 🎯 P22 — Trigger & Boundary Precision Testing (Near-Miss Matrix)

## Context

- **Problem:** Skill routing across the four `supernature-*` skills relies on compact YAML frontmatter `description` triggers (`Use when ...`) and minimal `AGENTS.md` triggers. Vague or overlapping wording can cause false positives (e.g., triggering planning ceremony on a trivial single-file fix), missed triggers, or sibling bleed between `supernature-baseline`, `supernature-sdlc`, `supernature-planning`, and `supernature-setup`.
- **Scope:** Define and execute a compact prompt matrix testing true positives, true negatives (no-skill controls), sibling near-miss pairs, and cross-layer boundary prompts across all four skills, then record any routing or boundary defects for follow-up fixes.
- **Non-Goals:**
  - Do not edit `skills/*/SKILL.md` during the test run itself (track any wording fixes in follow-up Plans).
  - Do not build an automated LLM evaluation harness or CI runner.
  - Do not duplicate the full 6-stage synthetic project walkthrough (tracked in `P21`).
- **Codebase Anchors:** `docs/skill-review.md` (§1 Skill Boundary & SSoT Ownership, §2 Frontmatter & Trigger invariant, §3 Dry Run protocol), `skills/supernature-planning/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-setup/SKILL.md`.

## Technical Plan & Constraints

- **Prompt Matrix (4 Categories, ~12–16 Prompts):**
  1. **True Positives (1–2 per skill):** Clear single-mode prompts for each of `supernature-planning`, `supernature-sdlc`, `supernature-baseline`, and `supernature-setup`.
  2. **True Negatives (No-Skill Controls):** Trivial single-file typo fix, pure code Q&A, single-line bug fix -> must **not** trigger `supernature-planning` or any other skill.
  3. **Sibling Near-Miss Pairs:**
     - `AGENTS.md` bootstrap or audit -> must trigger `supernature-baseline` (NOT `supernature-sdlc`).
     - Documenting architecture, testing strategy, or release gates -> must trigger `supernature-sdlc` (NOT `supernature-baseline` or `supernature-planning`).
     - Drafting a multi-file feature plan -> must trigger `supernature-planning` (NOT `supernature-sdlc`), and must stop before implementation without an explicit trigger.
     - Installing/updating vendored `.agents/skills/` -> must trigger `supernature-setup` (NOT manual editing or `supernature-baseline`).
  4. **Cross-Layer Boundary Prompts:** Prompts touching two adjacent layers (e.g., adding a project testing doc and referencing its command from `AGENTS.md`) -> verify clean SSoT delegation with zero prose duplication.
- **Evaluation Criteria:**
  - For each prompt record: expected skill(s), observed skill(s) activated, pass/fail result (false positive, false negative, sibling bleed, or clean match), and whether SSoT/human-gate invariants held.
- **Constraints:**
  - Test against a disposable repo fixture (or clean synthetic repo) with all four skills installed under `.agents/skills/` so routing reflects real downstream usage.
  - Keep prompts realistic, short, and free of explicit skill names so frontmatter `description` routing is genuinely tested.
- **Open Design Decisions:**
  1. **Session Isolation:** Run every prompt in a fresh session (strictest isolation per `docs/skill-review.md` §3) vs. one fresh session per matrix category.
  2. **Model Coverage:** Test on the primary model only vs. also spot-check on a smaller/faster model to verify trigger clarity without frontier intuition.
  3. **Findings Persistence:** Chat-only matrix report + follow-up Plans for defects vs. commit the prompt matrix under `docs/`.

## Implementation Checklist

1. Resolve Open Design Decisions 1–3 with the user.
2. Prepare the 12–16 prompt matrix (without naming skills in the prompts) and a clean disposable repo fixture with all four `supernature-*` skills installed under `.agents/skills/`.
3. Run all four matrix categories (True Positives, True Negatives, Sibling Near-Misses, Cross-Layer Boundaries) and log expected vs. observed activation and boundary compliance.
4. Summarize results in a pass/fail table highlighting any false positives, missed triggers, or sibling bleed.
5. Open follow-up Plans under `.planning/` for any confirmed trigger or boundary defects (or record zero defects found) and clean up any temporary fixture directory.
6. Doc-Sync `docs/skill-review.md` if new near-miss checks or criteria are adopted (or record `No documentation affected` with rationale), then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Every skill (`supernature-planning`, `supernature-sdlc`, `supernature-baseline`, `supernature-setup`) is covered by at least one true-positive prompt and one sibling near-miss prompt, plus no-skill control prompts.
- Pass/fail table records concrete observed activations for every prompt in the matrix.
- Inside this repo: `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `git status --short` is empty after follow-up Plan creation / archival.
- Doc-Sync targets: `docs/skill-review.md` (only if review criteria or dry-run prompts are persisted), or `No documentation affected` with rationale.
