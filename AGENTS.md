# 🧭 Project Rules

- Each `skills/<name>/` directory is self-contained (zero escaping links); each `.agents/skills/<name>/SKILL.md` is a non-symlinked forwarding shim with `1:1` frontmatter parity.
- Keep `README.md` and `.agents/skills/` shims in sync with `skills/` changes.
- Keep critiques and questions read-only; never rewrite or expand plans without explicit approval.
- No secrets or personal home paths; require human approval before destructive or remote Git actions.

<!-- from-scratch:start -->
## 🔗 from-scratch
- Plan before implementing non-trivial changes; take the fast-path without loading a workflow for clear, low-risk single-file fixes or pure Q&A.
- Track plans in `.planning/` per the `from-scratch-plan` skill.
- Run `from-scratch` diff review / sanity checks before closing multi-file plans or preparing a release.
<!-- from-scratch:end -->
