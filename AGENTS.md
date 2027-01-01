# 🧭 Project Rules

- Keep each `skills/<name>/` folder self-contained so it works when copied standalone into another repository.
- Expose each skill locally via a static forwarding file at `.agents/skills/<name>/SKILL.md` (skill discovery only indexes regular files).
- Keep critiques and questions read-only; never rewrite or expand plans without explicit approval.
- No secrets or personal home paths.

<!-- supernature:start -->
## 🔗 supernature
- Plan before implementing non-trivial changes; take the fast-path without loading a workflow for clear, low-risk single-file fixes or pure Q&A.
- Track plans in `.planning/` per the `supernature-plan` skill.
- Run `supernature` diff review / sanity checks before closing multi-file plans or preparing a release (per `CHANGELOG.md`).
<!-- supernature:end -->
