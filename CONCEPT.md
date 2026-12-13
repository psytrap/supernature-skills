# 🧭 Concept Notes

## 🔄 Downstream Skill Sync, Versioning & Setup

### 🎯 Settled Decisions
- **Naming & Downstream Layout:** Standardize on the `from-scratch-*` hyphenated prefix (`from-scratch-planning`, `from-scratch-sdlc`, `from-scratch-baseline`, `from-scratch-sync`) and flat downstream installs under `.agents/skills/from-scratch-<name>/` (harness-agnostic, `agentskills.io`-compliant, collision-free, visually grouped, zero shims/nesting), with upstream ownership tracked in `.agents/skills.lock.json`.
- **Sync Mechanism:** Pure agent-driven setup and update skill (`from-scratch-sync`, no bespoke sync CLI script) to sync downstream repositories with the latest release of `from-scratch-skills`.
- **Versioning:** Per-skill SemVer in each `skills/<name>/SKILL.md` frontmatter, paired with catalog git tags and commit SHAs recorded in a downstream lockfile.
- **Per-Project Configuration:** Deferred (to be decided later).

### 🧩 Draft Building Blocks (Next to Refine)
- **Upstream Release Surface:** Per-skill SemVer in frontmatter (`metadata.version` vs. top-level `version`), immutable catalog git tags (`vX.Y.Z`), and root `CHANGELOG.md` with explicit migration steps for `MAJOR` bumps.
- **Downstream Lockfile & Drift Guard:** `.agents/skills.lock.json` tracking `source`, `catalog_ref`, `catalog_commit`, and per-file `sha256` hashes verified via standard OS tools (`git`, `sha256sum`, `diff`) before overwriting or pruning files.
- **Bootstrap & Self-Update:** Initial install via global sync skill or upstream `SKILL.md` pointer; when vendored locally, update `from-scratch-sync` first and re-read it before syncing remaining skills.
