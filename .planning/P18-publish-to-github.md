# 🚀 P18 — Publish `supernature-skills` to GitHub

## Context

- **Problem:** `supernature-skills` is ready locally on branch `main` with `README.md` pointing to GitHub owner `psytrap`, but no GitHub repository or `origin` remote is configured, `README.md` still carries the `Draft: the public remote is not published yet.` notice, and the raw bootstrap URL (`https://raw.githubusercontent.com/psytrap/supernature-skills/main/skills/supernature-setup/SKILL.md`) is not yet live.
- **Scope:** After `P17` passes its pre-publish privacy and history audit, inspect/create the `psytrap/supernature-skills` GitHub repository, finalize `README.md` (remove the unpublished draft notice and commit the `psytrap` URL update), optionally cut an initial `vX.Y` release per `docs/releasing.md`, push `main` (and tags if released) to `origin`, and verify the live remote and raw bootstrap URL.
- **Non-Goals:**
  - Do not start before `P17` is completed (or explicitly waived by the user).
  - Do not force-push over an existing non-empty GitHub repository without pre-flight inspection and explicit user confirmation.
  - Do not dogfood `supernature-setup` against this repository (tracked separately in `P12`).
- **Codebase Anchors:** `README.md` (`## 🚀 Install / Update in a Project`), `docs/releasing.md` (Release Checklist & Always-Working `main` invariant), `docs/skill-review.md` (§4 checks), `skills/supernature-setup/migration.md`, `skills/supernature-setup/SKILL.md`.

## Technical Plan & Constraints

- **Hard Prerequisite Gate:** `P17` must pass with zero unresolved privacy leaks and a clean local working tree on `main`.
- **Remote Pre-Flight & Safety:**
  - Verify `gh auth status` and check whether `psytrap/supernature-skills` already exists on GitHub (`gh repo view psytrap/supernature-skills`).
  - If an existing `psytrap/supernature-skills` remote repository is found, inspect its branches, commits, tags, and open issues/PRs and require explicit user confirmation on disposition before modifying or pushing.
  - Confirm `git branch --show-current` is `main` and configure `origin` using the user's chosen protocol (SSH or HTTPS).
- **Publish & Release Surface (Per `docs/releasing.md`):**
  - Update `README.md` to remove `Draft: the public remote is not published yet.` once publishing, keeping the `psytrap` raw URL.
  - If cutting an initial catalog release (`v0.1` or `v1.0`), follow `docs/releasing.md` Release Checklist (`skills/supernature-setup/migration.md` `## Unreleased` -> `## vX.Y (YYYY-MM-DD)`, commit `docs(release): prepare vX.Y`, annotated tag `git tag -a vX.Y -m "Release vX.Y"`).
  - Push `main` (and `--follow-tags` if tagged) only after explicit confirmation of remote URL and repository visibility (`public` vs. `private`).
- **Post-Publish Smoke Check:**
  - Confirm `git ls-remote origin` matches local `HEAD` (`refs/heads/main`, and release tag if created).
  - For a public repository, verify HTTP `200` and byte-identical content for `https://raw.githubusercontent.com/psytrap/supernature-skills/main/skills/supernature-setup/SKILL.md`.
- **Open Design Decisions:**
  1. **Existing Remote Disposition:** Check whether `github.com/psytrap/supernature-skills` already exists; if so, decide whether to rename/archive the old repo first or replace it.
  2. **Visibility & Protocol:** Confirm `public` (required for unauthenticated `raw.githubusercontent.com` bootstrap prompt) vs. `private`, and SSH (`git@github.com:psytrap/supernature-skills.git`) vs. HTTPS.
  3. **Initial Release Tag:** Push `main` unreleased first (keeping `skills/supernature-setup/migration.md` under `## Unreleased`) vs. cut an initial release tag (`v0.1` or `v1.0`) per `docs/releasing.md`.
  4. **GitHub Repository Settings:** Optional description, topics, and `main` branch protection rules.

## Implementation Checklist

1. Verify `P17` is complete and resolve Open Design Decisions 1–4 with the user.
2. Check `gh auth status` and inspect whether `psytrap/supernature-skills` already exists on GitHub.
3. Finalize `README.md` (remove `Draft: the public remote is not published yet.` and include the `psytrap` owner URL) and commit atomically (`docs: finalize GitHub install URL in README`).
4. If an initial release tag is chosen, execute the `docs/releasing.md` Release Checklist (`skills/supernature-setup/migration.md`, `docs(release): prepare vX.Y`, annotated tag `vX.Y`).
5. Run all `docs/skill-review.md` §4 deterministic checks and confirm `git status --short` is empty.
6. With explicit confirmation of remote URL and visibility, create the GitHub repo (if absent), attach `origin`, and push `main` (plus `--follow-tags` if tagged).
7. Verify `git ls-remote origin` and, if public, verify HTTP `200` and `diff` parity for `https://raw.githubusercontent.com/psytrap/supernature-skills/main/skills/supernature-setup/SKILL.md`.
8. Doc-Sync `README.md`, `skills/supernature-setup/migration.md`, and `docs/releasing.md` if any publish detail changed, or record `No documentation affected` with rationale.
9. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, commit archival atomically, and push the archival commit to `origin/main` if confirmed.

## Verification & Doc-Sync

- All `docs/skill-review.md` §4 checks pass (`check_plan_index.py` exits `0`, `unittest` exits `0`, leak/coupling/symlink greps return empty).
- `git remote -v` points to `psytrap/supernature-skills` and `git branch -vv` tracks `origin/main`.
- `git ls-remote --heads origin main` matches local `git rev-parse HEAD` (and tag ref matches if created).
- For a public repository: `curl -fsSL https://raw.githubusercontent.com/psytrap/supernature-skills/main/skills/supernature-setup/SKILL.md | diff -u - skills/supernature-setup/SKILL.md` exits `0`.
- `git status --short` is empty.
- Doc-Sync targets: `README.md`, `skills/supernature-setup/migration.md` (if tagged), `docs/releasing.md` (if release workflow changes).
