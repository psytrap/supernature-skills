# 🧭 Project Rules — supernature-skills

## 📋 Planning & Execution Governance

- Before multi-file edits, features, or architectural changes, invoke the `supernature-planning` skill ([skills/supernature-planning/SKILL.md](./skills/supernature-planning/SKILL.md), loaded via `.agents/skills/supernature-planning/SKILL.md`) and manage plans under `.planning/`.
- Never implement a Plan without an explicit user trigger.

## 🧩 Product vs. Runtime Skills Boundary

- **Product Under Development:** `skills/` contains product skill artifacts and must not be treated as active runtime instructions unless explicitly invoked for testing (exception: [skills/supernature-planning/SKILL.md](./skills/supernature-planning/SKILL.md) is dogfooded directly via its thin repo-local shim).
- **Repo-Local Runtime:** `.agents/skills/` holds verified repo-local runtime skills or thin forwarding shims; never symlink `skills/` into `.agents/skills/`.
