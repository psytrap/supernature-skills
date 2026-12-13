# 🧭 P11 — Define Post-Sync Verification & Commit Convention for `from-scratch-sync`

## Context

- **Problem:** The first version of `from-scratch-sync` ships without a post-sync check and without a commit convention for sync changes (decision recorded in `CONCEPT.md`). After install or update, nothing verifies that the installed skills work or that the sync left a clean, reviewable history.
- **Scope:** Evaluate and specify, for a later version of `from-scratch-sync`:
  - whether and how a post-sync check runs (for example each installed skill's own check such as `check_plan_index.py`, or a generic smoke check);
  - the commit convention for sync changes (message format, one commit per sync, handling of `AGENTS.md` managed-block changes);
  - how a failed check is reported and whether it blocks the commit.
- **Non-Goals:**
  - Do not build or change `from-scratch-sync` in this Plan; it only produces the decision.
  - Do not add a sync CLI script (the sync stays agent-driven).
  - Do not decide drift handling (overwrite, keep, merge) or skill selection; those are separate topics in `CONCEPT.md`.
- **Codebase Anchors:** `CONCEPT.md`, `skills/from-scratch-planning/SKILL.md` (Verification Gate and atomic commit rules), `docs/skill-review.md`.

## Technical Plan & Constraints

- **Inputs to evaluate:** which installed skills ship deterministic checks today (only `from-scratch-planning`), whether a skill-level `check` entry should be a documented convention, and how other tools report sync results.
- **Constraints:** harness-agnostic; stdlib and OS tools only; no network needed for the check itself; human confirmation stays required before writes.
- **Open Design Decisions:**
  1. Per-skill check convention (documented command in each `SKILL.md`) vs. no checks.
  2. Commit convention: one commit per sync with a fixed message pattern vs. leave to the user.
  3. Failure behavior: report only vs. block the commit.

## Implementation Checklist

1. Resolve the three open design decisions with the user.
2. Record the outcome in `CONCEPT.md` (or the sync skill's own `SKILL.md` once it exists).
3. If a per-skill check convention is chosen, list the affected skills and open follow-up Plans for them.
4. Doc-Sync `CONCEPT.md` and `README.md` if affected, or record `No documentation affected` with rationale.
5. Commit atomically, then archive this Plan in `.planning/archive/<YYYY>-W<NN>/` and remove it from `.planning/README.md`.

## Verification & Doc-Sync

- `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
- `git status --short` is empty after the commits.
- Doc-Sync targets: `CONCEPT.md`; `README.md` only if a user-facing instruction changes.
