# ⚙️ P38 — Interactive Configuration Overview & Trigger Toggles in `supernature-setup`

## Context

- **Problem:** [skills/supernature-setup/SKILL.md](../skills/supernature-setup/SKILL.md) currently separates skill selection (Step 3) from managed `AGENTS.md` block updates (Step 7), provides no unified view of installed skills + active `AGENTS.md` trigger lines, does not let users toggle individual `AGENTS.md` activation lines independently of skill installation, and always clones upstream `main` even for local status/config tweaks.
- **Scope:** Upgrade `supernature-setup` to present a live configuration overview (derived from `.agents/skills/` and `AGENTS.md` with zero config files), allow per-skill toggling of `AGENTS.md` activation lines, support a local-only status/configure path (skipping upstream clone when no install/update is requested), broaden frontmatter `description` for natural status/configuration prompts, and adopt a self-documenting start marker (`<!-- supernature-skills:start (managed by supernature-setup) -->`, acceptable as a `v0.1` breaking change).
- **Non-Goals:**
  - Do not introduce any per-project config file or manifest (preserve `Convention Over Config` in `docs/skill-review.md`).
  - Do not hardcode harness-specific slash commands or add a 5th workflow trigger bullet to `AGENTS.md` (only the 1-line portable note below).
  - Do not exceed the `~30–60` line soft target in `skills/supernature-setup/SKILL.md`.
- **Codebase Anchors:** `skills/supernature-setup/SKILL.md`, `skills/supernature-setup/migration.md`, `docs/releasing.md` (§Managed `AGENTS.md` Trigger Block), `docs/skill-review.md` (§1 Boundary & §2 Convention Over Config), `README.md`.

## Technical Plan & Constraints

- **Natural Triggering (Frontmatter + Self-Documenting Marker):**
  - Broaden `skills/supernature-setup/SKILL.md` frontmatter `description` (`Use when installing, updating, configuring, checking status of, or removing supernature-* skills or toggling their AGENTS.md activation triggers in a repository.`).
  - Update the managed block start marker in `skills/supernature-setup/SKILL.md` and `docs/releasing.md` to `<!-- supernature-skills:start (managed by supernature-setup) -->` (keeping `<!-- supernature-skills:end -->`) so agents reading `AGENTS.md` immediately know which skill manages the block at zero visible line cost.
  - Include one visible portable header line inside the managed block: `_Ask for "configure supernature" to trigger \`supernature-setup\`._`
- **Local Configure/Status Fast-Path:**
  - When the user only asks to inspect status or toggle `AGENTS.md` trigger lines (no upstream install/update requested), skip Step 1 (`git clone`) and inspect `.agents/skills/supernature-*/VERSION` and `AGENTS.md` directly.
- **Unified Configuration Overview (Step 3):**
  - Present one live table: `Skill | Installed (VERSION) | AGENTS.md Line (ON/OFF) | Options`, allowing independent install/update/remove and per-skill `AGENTS.md` line toggles (`ON` by default for newly installed workflow skills, toggleable per line).
  - Step 7 rebuilds the managed block using only the confirmed `ON` lines, displays the diff, and writes after user confirmation.
- **Open Design Decisions:** None (`v0.1` breaking marker change approved by user).

## Implementation Checklist

1. Update `skills/supernature-setup/SKILL.md` (frontmatter `description`, local configure/status fast-path, unified Step 3 configuration table with per-skill `AGENTS.md` toggle, updated Step 7 marker and toggle-aware rebuild; keep `<= 60` lines).
2. Update `docs/releasing.md` (§Managed `AGENTS.md` Trigger Block marker and toggle notes), `README.md`, and `skills/supernature-setup/migration.md` (`## Unreleased` + marker migration note if needed).
3. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, `^(version|metadata):` grep, symlink check, `check_plan_index.py`, `unittest`).
4. Commit implementation + Doc-Sync atomically, then archive `P38` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-setup/SKILL.md` remains `<= 60` lines.
- All `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, leak/coupling/version/symlink greps) pass.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-setup/SKILL.md`, `skills/supernature-setup/migration.md`, `docs/releasing.md`, `README.md`.
