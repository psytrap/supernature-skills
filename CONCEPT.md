# 🧭 Concept Notes

## 🔄 Downstream Skill Sync, Versioning & Setup

### 🎯 Settled Decisions
- **Naming & Downstream Layout:** Standardize on the `from-scratch-*` hyphenated prefix (`from-scratch-planning`, `from-scratch-sdlc`, `from-scratch-baseline`, `from-scratch-sync`) and flat vendored installs committed directly to the downstream repo under `.agents/skills/from-scratch-<name>/` (harness-agnostic, `agentskills.io`-compliant, collision-free, visually grouped, zero shims/nesting).
- **No Lockfile & No Extra Provenance File:** Installed skills are committed in Git (providing reproducibility) and identified by the `from-scratch-*` prefix; no lockfile or separate release-tracking file is needed.
- **Sync Mechanism:** Pure agent-driven setup and update skill (`from-scratch-sync`, no bespoke sync CLI script) to sync downstream repositories with the latest release of `from-scratch-skills`, excluding `tests/` on downstream copy.
- **Versioning & Upstream Release Surface:** Two-part catalog release versioning (`vX.Y` git tags — `X` for breaking changes/migrations, `Y` for backward-compatible additions/fixes), stamped into each `skills/from-scratch-*/SKILL.md` YAML frontmatter (`metadata.version: "X.Y"`, plus `metadata.source` or repo URL in `from-scratch-sync`) when cutting a release. Root `CHANGELOG.md` documents per-release changes by skill and includes explicit migration steps for breaking (`X`) releases.
- **Drift & Orphan Detection:** Read the installed `metadata.version` from downstream `SKILL.md` frontmatter and run `diff -ru` against upstream tag `vX.Y` in `/tmp/` — because upstream and downstream frontmatter match byte-for-byte, `diff -ru` cleanly surfaces any local edits with full diff context and identifies deleted upstream files.
- **Per-Project Configuration:** Deferred (to be decided later).

### 🧩 Remaining Details to Refine
- **Bootstrap & Self-Update:** Initial install via global `from-scratch-sync` or upstream `SKILL.md` pointer; when vendored locally, update `from-scratch-sync` first and re-read it before syncing remaining skills.
