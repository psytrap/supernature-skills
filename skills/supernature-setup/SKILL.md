---
name: supernature-setup
description: >-
  Install, update, configure, inspect status of, and remove vendored
  `supernature-*` skills under `.agents/skills/` from upstream `main`, detect
  local drift via `VERSION` and `diff`, run documented release migrations with
  user approval, and manage the `AGENTS.md` activation block. Use when
  installing, updating, configuring, checking status of, or removing
  `supernature-*` skills or toggling their `AGENTS.md` activation triggers in
  a repository.
---

# 🔄 Downstream Skill Setup & Sync

Pure agent-driven setup and update workflow for vendored `supernature-*` skills using standard OS tools (`git`, `diff`, `cp`, `rm`, `mktemp`). Where `<skill>` denotes a full `supernature-*` directory name (e.g., `supernature-planning`).

## 🔗 AGENTS.md Trigger

None required as a workflow bullet. Activates on demand via its frontmatter `description`, the repository bootstrap prompt, or the portable 1-line note inside the managed `AGENTS.md` block (`_Ask for "configure supernature" to trigger \`supernature-setup\`._`).

## 🎯 Scope & Non-Goals

- **Install Layout:** Flat vendored folders under `.agents/skills/<skill>/` (excluding `tests/`), each containing a `VERSION` file (`X.Y-<short-hash>`). No lockfile and no `version` field in `SKILL.md`.
- **Intentional v1 Non-Goals:** No installer CLI script, no post-sync verification runner, no prescribed commit format, no per-project configuration manifest, and no offline or local-clone source path (syncs from remote `main`).

## ⚙️ Setup & Configure Procedure

- **Local Configure/Status Fast-Path:** If the user only asks to inspect status or toggle `AGENTS.md` activation lines (no upstream install/update requested), skip Steps 1–2 and 4–6: inspect `.agents/skills/supernature-*/VERSION` and `AGENTS.md` locally, present Step 3, and apply confirmed toggles in Step 7.

1. **Fetch Upstream `main`:** Ask the user for the upstream repository URL if unknown, then clone `main` (full history so prior commits can be diffed) into `mktemp -d /tmp/supernature-setup-XXXXXX`. Resolve target `<short-hash>` (`git rev-parse --short HEAD`) and the newest numeric `## v<X>.<Y>` release heading in upstream `skills/supernature-setup/migration.md` (ignore `## Release Template`; fallback `0.0` if unreleased).
2. **Bootstrap & Self-Update First:** If `.agents/skills/supernature-setup/` is absent, copy upstream `skills/supernature-setup/` there first (excluding `tests/`) and write `VERSION` (`X.Y-<short-hash>`). If already installed and its `VERSION` is missing or differs from target, run Step 4 on `supernature-setup`, update it first, and re-read its updated `SKILL.md` before syncing remaining skills.
3. **Configuration Overview & Selection (Human Gate):** Present one live table derived strictly from `.agents/skills/` and `AGENTS.md` (`Skill | Installed (VERSION) | AGENTS.md Line (ON/OFF) | Options`; flag missing `VERSION` as drifted/manual). Let the user independently choose which skills to install, update, keep, or remove and which installed workflow skills have their `AGENTS.md` line `ON` vs. `OFF` (default `ON` for newly installed workflow skills); require explicit confirmation before deleting any installed folder (including skills removed upstream).
4. **Drift Guard (Backup -> Merge or Dump):** For each selected installed `<skill>`, extract `<old-hash>` from `VERSION`, export upstream `<old-hash>` via `git archive <old-hash> skills/<skill>` into a temp directory, and run `diff -ru -x VERSION -x tests <export>/skills/<skill> .agents/skills/<skill>` (if `VERSION` is missing, diff against upstream `main` excluding `tests`). If any diff exists: back up `.agents/skills/<skill>` to `mktemp -d /tmp/supernature-setup-backup-XXXXXX`, report the exact path (noting `/tmp` does not survive reboot), display the diff, and offer **merge** (propose combined edits for confirmation) or **dump** (replace with upstream). Never overwrite local edits silently.
5. **Sync Files & Write `VERSION`:** For new, unmodified, or **dump** skills, copy upstream `skills/<skill>/` into `.agents/skills/<skill>/` excluding `tests/` and remove upstream-deleted files; for **merge** skills, apply the confirmed merged files and remove upstream-deleted files only as confirmed. Write `.agents/skills/<skill>/VERSION` containing `X.Y-<short-hash>`.
6. **Release Migrations (Human Gate):** Skip on fresh installs and when installed `X.Y` equals target `X.Y`. On updates where target `X.Y` is newer than installed `X.Y` (comparing numeric `(X, Y)` tuples), read any `Migration` blocks under numeric `## v<X>.<Y>` headings strictly after installed `X.Y` up to and including target `X.Y` in upstream `skills/supernature-setup/migration.md` (ignore `## Release Template`), show each step, and execute each step only after explicit user confirmation.
7. **Managed `AGENTS.md` Block (Human Gate):** Collect the 1-line `## 🔗 AGENTS.md Trigger` snippet for every installed skill whose `AGENTS.md` line is `ON` (omitting `OFF` lines and skills stating `None required`). Rebuild the single flat-bullet block between `<!-- supernature-skills:start (managed by supernature-setup) -->` and `<!-- supernature-skills:end -->` starting with `## 🔗 Supernature Skills` and `_Ask for "configure supernature" to trigger \`supernature-setup\`._` (upgrading any legacy `<!-- supernature-skills:start -->` marker; never edit outside markers; propose appending the block if markers are absent), display the diff, and write only after user confirmation.
8. **Cleanup:** Remove the temporary upstream clone and export directories; keep any drift backup directory and remind the user of its path.
