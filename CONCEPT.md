# 🧭 Concept Notes

## 🔄 Downstream Skill Sync, Versioning & Setup

### 🎯 Settled Decisions
- **Naming & Downstream Layout:** Standardize on the `from-scratch-*` hyphenated prefix (`from-scratch-planning`, `from-scratch-sdlc`, `from-scratch-baseline`, `from-scratch-sync`) and flat downstream installs under `.agents/skills/from-scratch-<name>/` (harness-agnostic, `agentskills.io`-compliant, collision-free, visually grouped, zero shims/nesting), with upstream ownership tracked in `.agents/skills.lock.json`.
- **Sync Mechanism:** Pure agent-driven setup and update skill (`from-scratch-sync`, no bespoke sync CLI script) to sync downstream repositories with the latest release of `from-scratch-skills`.
- **Versioning & Upstream Release Surface:** Use two-part catalog Git release tags (`vX.Y` — `X` for breaking changes/migrations, `Y` for backward-compatible additions/fixes) + immutable commit SHAs + per-file `sha256` hashes for fetching, pinning, and change/drift detection — no `metadata.version` overhead in `SKILL.md` frontmatter. Root `CHANGELOG.md` documents per-release changes by skill and includes explicit migration steps for breaking (`X`) releases.
- **Per-Project Configuration:** Deferred (to be decided later).

### 🧩 Draft Building Blocks (Next to Refine)
- **Downstream Lockfile & Drift Guard:** `.agents/skills.lock.json` schema (`source`, `catalog_ref`, `catalog_commit`, installed skills + per-file `sha256`), vendored file scope (`SKILL.md`, `scripts/`, `references/`, excluding `tests/`), and drift/orphan checks via standard OS tools (`git`, `sha256sum`, `diff`).
- **Bootstrap & Self-Update:** Initial install via global sync skill or upstream `SKILL.md` pointer; when vendored locally, update `from-scratch-sync` first and re-read it before syncing remaining skills.
