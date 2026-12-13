# 🧭 Project Rules — from-scratch-skills

## 📋 Planning & Execution Governance

- Before multi-file edits, features, or architectural changes, invoke the `from-scratch-planning` skill ([skills/from-scratch-planning/SKILL.md](./skills/from-scratch-planning/SKILL.md), loaded via `.agents/skills/from-scratch-planning/SKILL.md`) and manage plans under `.planning/`.
- Never implement a Plan without an explicit user trigger.

## 🧩 Product vs. Runtime Skills Boundary

- **Product Under Development:** `skills/` contains product skill artifacts and must not be treated as active runtime instructions unless explicitly invoked for testing (exception: [skills/from-scratch-planning/SKILL.md](./skills/from-scratch-planning/SKILL.md) is dogfooded directly via its thin repo-local shim).
- **Repo-Local Runtime:** `.agents/skills/` holds verified repo-local runtime skills or thin forwarding shims; never symlink `skills/` into `.agents/skills/`.
