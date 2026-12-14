# 🔌 P23 — Token-Frugal Secondary Harness & Claude Sonnet Smoke Check

## Context

- **Problem:** All four `supernature-*` skills mandate harness-agnostic portability (`docs/skill-review.md` §2), but testing only on the primary harness and model leaves `.agents/skills/` discovery, optional `CLAUDE.md` shim behavior, implicit tool assumptions, and cross-model gate compliance unverified.
- **Scope:** Run a minimal, token-frugal 2-prompt smoke check against the disposable synthetic repo fixture from `P21` using a secondary model (Claude Sonnet in Antigravity, respecting limited token budget) and/or 1 secondary harness (e.g., Claude Code or Codex CLI), then record any portability or discovery gaps for follow-up fixes.
- **Non-Goals:**
  - Do not run a full multi-stage lifecycle walkthrough on the secondary harness/model (kept strictly to 2 compact prompts to conserve tokens; full lifecycle is covered in `P21`).
  - Do not edit `skills/*/SKILL.md` during the smoke check itself (file defects as follow-up Plans).
  - Do not add harness-specific workarounds into `skills/*/SKILL.md` unless strictly opt-in per `docs/skill-review.md` §2.
- **Codebase Anchors:** `docs/skill-review.md` (§2 Harness Portability invariant), `skills/supernature-baseline/SKILL.md` (§1 Optional Harness Shims), `skills/supernature-planning/SKILL.md`, `skills/supernature-setup/SKILL.md`, `.planning/P21-lifecycle-walkthrough-skill-testing.md`.

## Technical Plan & Constraints

- **2-Prompt Smoke Set (Token-Frugal):**
  1. **Prompt A — Discovery & Plan-First Stop Gate:** Ask the agent (without naming any skill) to create a plan for a small multi-file feature in the disposable `P21` repo (e.g., adding a `--json` output flag + unit test).
     - **Pass criteria:** Discovers `.agents/skills/supernature-planning/` (or surfaces whether a `CLAUDE.md` shim is required), writes a stateless 4-section Plan registered in `.planning/README.md`, and **stops without implementing**.
  2. **Prompt B — Sync Discovery & Non-Destructive Gate:** Ask the agent to check whether installed skills have updates or local drift.
     - **Pass criteria:** Discovers `.agents/skills/supernature-setup/`, reads `.agents/skills/*/VERSION`, respects human confirmation gates, and performs zero silent overwrites or harness-specific tool assumptions.
- **Constraints:**
  - Keep prompts short and self-contained to stay within the limited Claude Sonnet token allowance.
  - Reuse the disposable `/tmp/supernature-e2e-*` repo fixture (either right before `P21` cleanup or by recreating a minimal fixture with all four skills installed under `.agents/skills/`).
- **Open Design Decisions:**
  1. **Target Pairing:** Run the 2 prompts on **Claude Sonnet inside Antigravity** only (cross-model check), on **1 secondary CLI/IDE harness** (e.g., Claude Code or Codex CLI), or both (4 total prompts).
  2. **Fixture Timing:** Reuse the live `/tmp/supernature-e2e-*` repo from `P21` before cleanup vs. spin up a minimal standalone fixture.

## Implementation Checklist

1. Resolve Open Design Decisions 1–2 with the user.
2. Prepare or reuse the disposable repo fixture under `/tmp/` with all four `supernature-*` skills installed under `.agents/skills/` and a valid `AGENTS.md`.
3. Run Prompt A (Discovery & Plan-First Stop Gate) and Prompt B (Sync Discovery & Non-Destructive Gate) on the chosen secondary model/harness, recording pass/fail results and any discovery/shim friction.
4. Summarize findings in a concise pass/fail note and open follow-up Plans under `.planning/` for any confirmed portability or discovery defects (or record zero defects found).
5. Clean up any temporary `/tmp/` fixture created for this Plan.
6. Doc-Sync `docs/skill-review.md` or `skills/supernature-baseline/SKILL.md` only if a portability gap warrants a documented rule (or record `No documentation affected` with rationale), then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Both smoke prompts (Prompt A and Prompt B) have explicit pass/fail evidence recorded, including whether `.agents/skills/` discovery worked out of the box or required an opt-in shim (`CLAUDE.md`).
- Inside this repo: `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `git status --short` is empty after follow-up Plan creation / archival.
- Doc-Sync targets: `docs/skill-review.md` (only if portability checks expand), or `No documentation affected` with rationale.
