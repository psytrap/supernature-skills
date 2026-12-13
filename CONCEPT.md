# 🧭 Concept Notes

## 🔄 Downstream Skill Sync, Versioning & Setup

### 🎯 Settled Decisions
- **Naming & Downstream Layout:** Standardize on the `from-scratch-*` hyphenated prefix (`from-scratch-planning`, `from-scratch-sdlc`, `from-scratch-baseline`, `from-scratch-sync`) and flat vendored installs committed directly to the downstream repo under `.agents/skills/from-scratch-<name>/` (harness-agnostic, `agentskills.io`-compliant, collision-free, visually grouped, zero shims/nesting).
- **No Lockfile:** Because installed skills are committed in Git (providing reproducibility) and identified by the `from-scratch-*` prefix, no per-file hash lockfile is needed.
- **Sync Mechanism:** Pure agent-driven setup and update skill (`from-scratch-sync`, no bespoke sync CLI script) to sync downstream repositories with the latest release of `from-scratch-skills`, excluding `tests/` on downstream copy.
- **Versioning & Upstream Release Surface:** Two-part catalog Git release tags (`vX.Y` — `X` for breaking changes/migrations, `Y` for backward-compatible additions/fixes) + root `CHANGELOG.md` documenting per-release changes by skill and explicit migration steps for breaking (`X`) releases; no `metadata.version` overhead in `SKILL.md` frontmatter.
- **Drift & Orphan Detection:** Compare local `.agents/skills/from-scratch-*/` against the previously synced upstream `vX.Y` tag in `/tmp/` via `diff -ru` (detects local edits with full diff context and identifies deleted upstream files without storing file hashes).
- **Per-Project Configuration:** Deferred (to be decided later).

### 🧩 Remaining Details to Refine
- **Minimal Release Provenance:** Where to record the 2 lines (`source` URL/path + last synced `vX.Y` tag) in a downstream repo (e.g., `.agents/README.md`, `AGENTS.md`, or `.agents/from-scratch.md`).
- **Bootstrap & Self-Update:** Initial install via global `from-scratch-sync` or upstream `SKILL.md` pointer; when vendored locally, update `from-scratch-sync` first and re-read it before syncing remaining skills.
