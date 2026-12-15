# 🔵 Flow B — Iterative Planning & Verified Development (1 -> N)

Execute non-trivial changes through a four-step loop adapting to the repository's own tracking and testing conventions.

## 🎯 Step 1 — Load SSoT & Frame the Slice

- Read `AGENTS.md` (if present), specs, and affected code first to honor non-goals, invariants, runnable commands, and the project's plan-tracking convention.
- Verify alignment against **non-goals**: surface any contradiction immediately rather than silently expanding scope.
- Carve a thin, end-to-end verifiable **vertical slice**: if the request is broad or underspecified, propose a concrete cut-line (in-slice vs. deferred) and resolve behavioral ambiguities with the user before planning implementation.

## 📋 Step 2 — Inspect, Plan & Human Approval Gate

- Inspect real target modules, interfaces, and test harnesses first (never plan against guessed paths or signatures).
- Record or present a concise change plan in **the project's chosen tracking format** (`.planning/P<NN>-<slug>.md` stateless and registered `1:1` in `.planning/README.md`, rolling `PLAN.md`, issue/ADR note, or inline brief) covering four essentials:
  1. **Outcome & Cut-Line:** Observable behavior change and explicit non-goals for this increment.
  2. **Design, Invariants & Trade-Offs:** Affected boundaries/interfaces, state/error invariants, failure modes, and key alternatives if non-obvious.
  3. **Ordered Atomic Steps:** Small, cohesive file/module steps that keep the codebase verifiable at each boundary.
  4. **Verification & Truth-Sync Targets:** Exact checks across affected layers (unit + unmocked integration/E2E tests or reproducers to add/run) and exact docs/contracts to sync.
- **Hard Stop Gate:** Authoring or revising a plan **never** authorizes implementation. Wait for an explicit human trigger to execute.

## ⚡ Step 3 — Atomic Build & Empirical Verification Loop

- Execute approved steps one cohesive unit at a time:
  - **Test / Reproducer Grounding:** Establish a failing automated test, reproducer, or deterministic check for the target behavior/defect before or alongside minimal implementation — never batch large multi-file edits before running verification.
  - **Narrowest Check Per Step:** Run the fastest relevant test, typecheck, or build command after each atomic edit and verify actual output.
  - **Root-Cause Failure Discipline:** On failure, inspect the real trace/output, verify the root cause, and fix `1` root cause per step. Never stack symptom workarounds, weaken assertions, or mute errors.
  - **Re-Plan Trigger:** If empirical reality invalidates a core plan assumption or expands blast radius, **stop, report the finding, and re-align the plan** with the human instead of improvising silently.
  - **Disjoint Parallelism:** Run parallel subtasks only across strictly disjoint write scopes with locked interfaces.

## 🔄 Step 4 — Truth Sync, Context Pruning & Close

- Run the full offline test suite from `AGENTS.md` (static/lint, unit, unmocked integration/E2E, plus any local pre-release check when build, packaging, config, or deployment code changes); note any skipped live/staging checks and get human approval before touching shared environments or release targets.
- **Sync Enduring Truth:** Update affected specs, `README.md`, architecture notes, or `AGENTS.md` commands in the same increment without paraphrasing code.
- **Prune Hot Context:** Retire, check off, or archive completed transient plan state per the project's tracking convention so stale plans never accumulate in active agent context. When `.planning/` is used, move completed plans to `.planning/archive/` (if archiving is enabled) or delete them, remove closed entries from `.planning/README.md` (`1:1` open-file parity, zero archive links), and sync any opt-in `## Roadmap` section.
- Leave a clean, commit-ready state (committing atomically when requested or per repo convention) and state verified results plus any newly surfaced follow-up slice.
