# 🏷️ P20 — Cut Initial Catalog Version (`v0.1`)

## Context

- **Problem:** Although [docs/releasing.md](../docs/releasing.md) defines the pseudo-SemVer catalog release contract (`vX.Y`, annotated Git tags, and release entries in [skills/supernature-sync/migration.md](../skills/supernature-sync/migration.md)), the repository currently has zero Git tags and all entries in `skills/supernature-sync/migration.md` remain under `## Unreleased`. As a result, `supernature-sync` falls back to version `0.0-<short-hash>` instead of a real release version.
- **Scope:** Execute the [docs/releasing.md](../docs/releasing.md) Release Checklist to cut the repository's first catalog version (`v0.1`): verify all skill-review and trigger-contract gates, promote `## Unreleased` entries in `skills/supernature-sync/migration.md` into `## v0.1 (YYYY-MM-DD)`, commit the release notes atomically, and create the annotated Git tag `v0.1`.
- **Non-Goals:**
  - Do not add frontmatter `version:` / `metadata.version` keys to `skills/*/SKILL.md` or add an upstream `VERSION` file (prohibited by `docs/releasing.md`).
  - Do not introduce per-skill versioning or 3-part SemVer (`vX.Y.Z`).
  - Do not push `main` or tags to GitHub if `origin` is not yet configured (remote creation and push are handled in `P18`).
- **Codebase Anchors:** `docs/releasing.md` (§Release Checklist), `skills/supernature-sync/migration.md` (`## Unreleased` and `## Release Template`), `skills/supernature-sync/SKILL.md` (Step 1 version resolution), `docs/skill-review.md` (§4 checks), `skills/*/SKILL.md` (`AGENTS.md` trigger sections).

## Technical Plan & Constraints

- **Release Contract (`docs/releasing.md`):**
  - Pseudo-SemVer `vX.Y`: `X` = major changes; `Y` = development iterations.
  - Annotated tag format: `git tag -a v0.1 -m "Release v0.1"`.
  - Commit message format: `docs(release): prepare v0.1`.
  - No `#### Migration` block is needed for an initial release unless downstream action beyond copying skill files is required.
- **Ordering Pitfall (`P17` History Rewrite):** If `P17` (pre-publish privacy and history audit) will rewrite Git history (for example, changing commit author/committer emails), execute `P17` **before** cutting the annotated Git tag in `P20` so the tag points to the final post-audit commit hash without needing re-tagging.
- **Settled Design Decisions:**
  1. **Initial Version Number:** `v0.1` (initial development iteration under pseudo-SemVer).
- **Open Design Decisions:**
  1. **Execution Order Relative to `P17`:** Run `P17` first (recommended if any history/email rewrite is expected) vs. tag local `main` now.
  2. **Release Notes Review:** Promote the existing 4-skill `## Unreleased` entries in `skills/supernature-sync/migration.md` as-is vs. revise wording before tagging.

## Implementation Checklist

1. Resolve Open Design Decisions 1–2 with the user (ordering vs. `P17` and `## Unreleased` wording).
2. Run all deterministic checks from `docs/skill-review.md` §4 (`wc -lw`, leak grep, `.planning/` coupling grep with `--exclude=migration.md`, symlink check, `check_plan_index.py`, and `unittest` suite) and confirm zero `metadata:`/`version:` keys in `skills/*/SKILL.md`.
3. Verify every installable skill (`skills/*/SKILL.md`) has a documented `## 🔗 AGENTS.md Trigger` (or `## 🔗 Minimal AGENTS.md Trigger`) section.
4. Move the `## Unreleased` entries in `skills/supernature-sync/migration.md` into `## v0.1 (YYYY-MM-DD)` (preserving an empty `## Unreleased` section or omitting it until new changes land, and keeping `## Release Template` intact).
5. Commit the release notes update cleanly (`docs(release): prepare v0.1`).
6. Create the annotated Git tag: `git tag -a v0.1 -m "Release v0.1"`.
7. If `origin` is already configured and the user confirms, push `main` and tags (`git push origin main --follow-tags`); otherwise note that `P18` will push the tag alongside `main`.
8. Doc-Sync `README.md`, `docs/releasing.md`, or `P18` if affected (or record `No documentation affected` with rationale), then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- All `docs/skill-review.md` §4 deterministic checks pass (`check_plan_index.py` exits `0`, `unittest` exits `0`, leak/coupling/symlink greps empty).
- `grep -rnE '^(version|metadata):' skills/*/SKILL.md || true` returns empty.
- `grep -rnE '^## 🔗 (Minimal )?AGENTS\.md Trigger' skills/*/SKILL.md` matches all 4 skills.
- `git tag -l 'v*' --format='%(refname:short) %(objecttype) %(subject)'` shows `v0.1 tag Release v0.1` pointing to the `docs(release): prepare v0.1` commit.
- `git status --short` is empty after release and archival commits.
- Doc-Sync targets: `skills/supernature-sync/migration.md`; `P18` (if initial release tag decision is resolved by executing `P20` first), or `No documentation affected` with rationale.
