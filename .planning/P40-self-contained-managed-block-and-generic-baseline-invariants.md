# 🔗 P40 — Self-Contained Managed `AGENTS.md` Block & Generic Baseline Invariants

## Context

- **Problem:** Currently the `## 🔗 ...` heading sits *outside* the `<!-- supernature-skills:start (managed by supernature-setup) -->` ... `<!-- supernature-skills:end -->` markers (risking orphaned bullets when appended to a downstream `AGENTS.md`), and generic baseline invariants (non-destructive defaults, epistemic honesty, offline deterministic tests, no secrets) are duplicated manually outside the managed block instead of being emitted by `supernature-baseline`.
- **Scope:** Move the section heading (`## 🔗 Supernature Skills`) inside the managed markers so the block is self-contained, update `skills/supernature-baseline/SKILL.md`'s `## 🔗 AGENTS.md Trigger` snippet to emit generic baseline invariants alongside standing session hygiene (`Baseline & hygiene`), update `skills/supernature-setup/SKILL.md` Step 7 and `docs/releasing.md` accordingly, and clean up this repository's `AGENTS.md` so only truly repo-specific rules sit outside the markers.
- **Non-Goals:**
  - Do not put repo-specific paths (SSoT file paths, `stdlib-only Python`, product-vs-runtime boundary) inside the managed markers (`supernature-setup` Step 7 must remain cleanly regenerable from `SKILL.md` snippets).
  - Do not exceed `<= 60` lines in `skills/supernature-baseline/SKILL.md` or `skills/supernature-setup/SKILL.md`.
- **Codebase Anchors:** `skills/supernature-baseline/SKILL.md`, `skills/supernature-setup/SKILL.md` (Step 7), `docs/releasing.md` (§Managed `AGENTS.md` Trigger Block), `skills/supernature-setup/migration.md` (`## Unreleased`), `AGENTS.md`.

## Technical Plan & Constraints

- **Self-Contained Managed Block (`supernature-setup` Step 7 & `docs/releasing.md`):**
  ```markdown
  <!-- supernature-skills:start (managed by supernature-setup) -->
  ## 🔗 Supernature Skills
  _Ask for "configure supernature" to trigger `supernature-setup`._
  - **Plan-first:** ...
  - **Scope-first:** ...
  - **SDLC docs:** ...
  - **Baseline & hygiene:** non-destructive defaults, epistemic honesty, offline deterministic tests, no secrets; atomic edits (`1` file/module per step), narrowest deterministic verification (`1` root cause/step), `1`-sentence pre-tool narration (cite paths/symbols, no recap), track `3+` steps, cap subagent handoffs (`<= ~200` tokens) — invoke `supernature-baseline` for full details or `AGENTS.md` bootstrap/audit.
  <!-- supernature-skills:end -->
  ```
- **Repo-Owned Section in `AGENTS.md` (Outside Markers):**
  - Keep `## 🧩 Repository Specifics` outside markers with only repo-specific rules: `Product vs. Runtime Boundary`, this repo's `SSoT order` file paths, and `Repo constraints` (`stdlib-only Python` scripts).
- **Open Design Decisions:** None (Option A + in-marker heading confirmed by user).

## Implementation Checklist

1. Update `skills/supernature-baseline/SKILL.md` (`## 🔗 AGENTS.md Trigger` snippet -> `Baseline & hygiene` covering generic invariants + session hygiene; keep `<= 60` lines).
2. Update `skills/supernature-setup/SKILL.md` Step 7 to include `## 🔗 Supernature Skills` as the first line inside `<!-- supernature-skills:start (managed by supernature-setup) -->` ... `<!-- supernature-skills:end -->` above the portable note.
3. Update `docs/releasing.md` (§Managed `AGENTS.md` Trigger Block) and `skills/supernature-setup/migration.md` (`## Unreleased`).
4. Update `AGENTS.md` to match the self-contained managed block + compact `## 🧩 Repository Specifics` outside markers.
5. Run all `docs/skill-review.md` §4 checks (`wc -lw`, leak grep, `.planning/` coupling grep, `^(version|metadata):` grep, symlink check, `check_plan_index.py`, `unittest`) and `wc -l AGENTS.md`.
6. Commit implementation + Doc-Sync atomically, then archive `P40` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-baseline/SKILL.md` and `wc -lw skills/supernature-setup/SKILL.md` remain `<= 60` lines.
- `wc -l AGENTS.md` remains `<= 150` lines (expected `~18` lines).
- All `docs/skill-review.md` §4 checks (`check_plan_index.py`, `unittest`, leak/coupling/version/symlink greps) pass and `git status --short` is empty.
- Doc-Sync targets: `skills/supernature-baseline/SKILL.md`, `skills/supernature-setup/SKILL.md`, `skills/supernature-setup/migration.md`, `docs/releasing.md`, `AGENTS.md`.
