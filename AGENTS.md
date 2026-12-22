# 🧭 Project Rules

- Keep each `skills/<name>/` folder self-contained so it works when copied standalone into another repository.
- Expose each skill locally via a static forwarding file at `.agents/skills/<name>/SKILL.md` (skill discovery only indexes regular files).
- Keep critiques and questions read-only; never rewrite or expand plans without explicit approval.
- No secrets or personal home paths.

<!-- from-scratch:start -->
## 🔗 from-scratch
- Plan before implementing non-trivial changes; take the fast-path without loading a workflow for clear, low-risk single-file fixes or pure Q&A.
- Track plans in `.planning/` per the `from-scratch-plan` skill.
- Run `from-scratch` diff review / sanity checks before closing multi-file plans or preparing a release.
<!-- from-scratch:end -->
