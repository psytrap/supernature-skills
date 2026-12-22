# P06: Add Versioning & Release Gate to Project

## Scope
- **Goal:** Add low-ceremony project versioning, release notes, and tag-pinning support suited to plain-Git skill copying, gated by `/from-scratch` checks and human approval.
- **Open Choices (defaulting to Option 1 on each unless changed before execution):**
  - **Version scheme:**
    1. *(Default)* SemVer `vX.Y.Z` (`0.x.y` while stabilizing; `MAJOR` for skill/path/marker breaking changes, `MINOR` for new checks/templates, `PATCH` for wording fixes).
    2. Two-part `vX.Y` (`X` major, `Y` iteration, as in `supernature-skills`).
  - **Artifact footprint:**
    1. *(Default)* Annotated Git tags + `CHANGELOG.md` only (zero `version:` keys in `SKILL.md` frontmatter and zero `VERSION` files inside `skills/` that drift on `main`; downstream diffs via `diff -ru` or `--branch <tag>`).
    2. Also include a 1-line `skills/<name>/VERSION` file bumped at release time so `cp -r` copies the version string into downstream `.agents/skills/<name>/`.
- **Non-Goals:** Package-registry publishing (`npm`/PyPI), adding `version:` keys to `SKILL.md` YAML frontmatter, or creating tags / pushing to remotes without explicit human approval.
- **Files:** `CHANGELOG.md`, `README.md`, `AGENTS.md`

## Steps
1. Create `CHANGELOG.md` with the versioning rule, an `## Unreleased` section capturing the current `from-scratch` + `from-scratch-plan` baseline (noting optional `Migration` notes when downstream action beyond `cp -r` is needed), and a 4-step release gate (`/from-scratch` check -> finalize `CHANGELOG.md` section -> commit -> human-approved `git tag -a`).
2. Update `README.md`: note optional `--branch <tag>` release pinning in `## 🚀 Install / Update` and add `CHANGELOG.md` to `## 📂 Repository Layout`.
3. Ensure `AGENTS.md` keeps `CHANGELOG.md` synced on release prep alongside the existing `/from-scratch` pre-release check and human approval gate.
4. Run `from-scratch` diff/sanity checks, then close `P06` by deleting `.planning/P06-add-project-versioning.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/<name>/` (`0` escaping links) and `1:1` `.agents/skills/` shim frontmatter parity remain untouched (`0` extra frontmatter keys).
- Hygiene check (no secrets or personal paths) and `README.md` / `AGENTS.md` / `CHANGELOG.md` consistency.
