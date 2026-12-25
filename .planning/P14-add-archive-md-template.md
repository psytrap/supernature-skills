# P14: Add `.planning/archive.md` Template to `supernature-plan`

## Scope
- **Goal:** Provide a minimal template for `.planning/archive.md` when a project selects the `Minimal archive` archival option in `supernature-plan`.
- **Non-Goals:** Changing `Compact`/`Full` plan templates, enabling `.planning/archive.md` in this repo (which uses delete-on-close), or modifying `supernature`.
- **Files:** `skills/supernature-plan/SKILL.md`, `skills/supernature-plan/references/planning-readme.md` (or a new `skills/supernature-plan/references/archive.md` — confirm before execution)

## Steps
1. Confirm template format (e.g., flat table with `Plan`, `Date`, `Summary`) and placement (section in `references/planning-readme.md` vs. standalone `references/archive.md`) with the user.
2. Add the `.planning/archive.md` template to `skills/supernature-plan/` and link it from `skills/supernature-plan/SKILL.md` (`Minimal archive`).
3. Sync `README.md` (`## 📂 Repository Layout`) if a new reference file is added.
4. Close `P14` by deleting `.planning/P14-add-archive-md-template.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature-plan/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- `README.md` layout sync if a new reference file is added; otherwise no docs affected.
