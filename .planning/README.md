# 📋 Planning Index

Open project Plans under `.planning/`. Completed Plans are moved to `.planning/archive/<YYYY>-W<NN>/` and removed from this index.

| Plan | Summary |
| :--- | :--- |
| [P02](./P02-evaluate-sdlc-doc-manifest.md) | Evaluate project-level SDLC documentation manifests, discovery mechanisms, and alignment with standard repository documentation conventions. |
| [P11](./P11-define-sync-verification-and-commit-convention.md) | Define the post-sync verification and commit convention for a later version of `supernature-sync` (deferred from the first version). |
| [P12](./P12-dogfood-from-scratch-skills.md) | Stub: apply the `supernature-*` skills to this repository itself via the planned sync flow, once the prerequisites exist. |
| [P17](./P17-pre-publish-privacy-and-history-audit.md) | Audit working tree, Git history, commit identities, and repo hygiene for privacy leaks and public-readiness gaps before GitHub publication. |
| [P18](./P18-publish-to-github.md) | Create/configure the `psytrap/supernature-skills` GitHub remote, finalize `README.md`, optionally cut an initial `vX.Y` release, and push `main` after `P17` passes. |
| [P19](./P19-adopt-pseudo-semver-and-release-migrations.md) | Redefine `vX.Y` as pseudo-SemVer (`X` = major changes, `Y` = development iterations), move release/migration tracking to `skills/supernature-sync/migration.md` (removing root `CHANGELOG.md`), and scan `(installed, target]` releases in `supernature-sync`. |
