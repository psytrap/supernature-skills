# 📦 Changelog

## 🛡️ Versioning & Release Gate

- **Scheme:** Two-digit weak SemVer `X.Y` paired with annotated Git tags `vX.Y`:
  - `X` (major): Major releases and major milestones.
  - `Y` (minor): Bumped frequently for iterative improvements, new checks, templates, and fixes.
- **Version Stamp:** `metadata.version` in `skills/*/SKILL.md` YAML frontmatter so plain-Git `cp -r` copies carry their installed version. Include a `Migration` note on any release requiring downstream edits beyond `cp -r`.
- **Release Gate:**
  1. Run `/from-scratch` sanity checks and diff review, plus [tests/scenarios.md](./tests/scenarios.md) on major version bumps (`X`) and releases.
  2. Set `metadata.version` in `skills/*/SKILL.md` and finalize the release entry below.
  3. Commit and create an annotated tag (`git tag -a vX.Y -m "vX.Y"`) only after explicit human approval.

## 🔖 [0.1] — Unreleased

- `from-scratch`: Engineering practices discovery (`.agents/from-scratch.md`), lifecycle hooks, and read-only sanity checks (`Docs`, `Testing & Delivery`, `Diff Review`).
- `from-scratch-plan`: Standalone planning module supporting `Inline`, `Rolling PLAN.md`, `Structured .planning/` (with `planning-readme.md` and `templates.md` references), and `External Tracker`, wired via fenced `<!-- from-scratch:start -->` rules in `AGENTS.md`.
