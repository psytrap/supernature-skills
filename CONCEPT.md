# 🧭 Concept Notes

## 🔄 Downstream Skill Sync, Versioning & Setup

### 🎯 Settled Decisions
- **Naming & Downstream Layout:** Standardize on the `from-scratch-*` hyphenated prefix (`from-scratch-planning`, `from-scratch-sdlc`, `from-scratch-baseline`, `from-scratch-sync`) and flat vendored installs committed directly to the downstream repo under `.agents/skills/from-scratch-<name>/` (harness-agnostic, `agentskills.io`-compliant, collision-free, visually grouped, zero shims/nesting).
- **No Lockfile & Untouched `SKILL.md` Frontmatter:** Installed skills are committed in Git (providing reproducibility) and identified by the `from-scratch-*` prefix; no lockfile is needed and `SKILL.md` frontmatter carries no version field (staying strictly `agentskills.io`-compliant).
- **Sync Mechanism:** Pure agent-driven setup and update skill (`from-scratch-sync`, no bespoke sync CLI script) to sync downstream repositories with the latest release of `from-scratch-skills`, excluding `tests/` on downstream copy.
- **Versioning & Upstream Release Surface:** Two-part catalog Git release tags (`vX.Y` — `X` for breaking changes/migrations, `Y` for backward-compatible additions/fixes) + root `CHANGELOG.md` documenting per-release changes by skill and explicit migration steps for breaking (`X`) releases. Upstream `skills/from-scratch-*/` contains no `VERSION` file.
- **Per-Skill Downstream `VERSION` File:** On install or update, `from-scratch-sync` writes a `VERSION` file inside each installed skill folder (`.agents/skills/from-scratch-<name>/VERSION`) containing `X.Y-<short-hash>` (the synced catalog tag and resolved upstream commit short SHA).
- **Drift & Orphan Detection:** Read `X.Y-<short-hash>` from each installed skill's `VERSION` file and run `diff -ru -x VERSION` against upstream `<short-hash>` in `/tmp/` — because all upstream files remain byte-for-byte unmodified, any diff cleanly surfaces local edits with full context and identifies deleted upstream files.
- **Bootstrap & Self-Update:** The project `README.md` carries a copy&paste prompt telling the user's agent to read the upstream `from-scratch-sync/SKILL.md` on the latest release (no pinned version; latest = highest `vX.Y` tag) and follow it. `from-scratch-sync` installs itself and the chosen skills into `.agents/skills/from-scratch-*/` with `VERSION` files. On later runs it updates itself first and re-reads its own `SKILL.md` before syncing other skills. No installer CLI.
- **Per-Project Configuration:** Deferred (to be decided later).
