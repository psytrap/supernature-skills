# 🧭 Project Rules — from-scratch-skills

## 📋 Planning & Execution Governance

This project is strictly managed according to the repo-local `planning` skill (`.agents/skills/planning/SKILL.md`):

- **Plan-Driven Execution:** Specify non-trivial features, cross-file refactorings, and architectural changes as a stateless Plan in `.planning/P<NN>-<ascii-kebab-slug>.md` (4-section Plan format, zero internal status fields) before implementation.
- **Explicit Implementation Trigger:** Creating or updating a plan never authorizes implementation; start implementation only upon explicit user request.
- **Index Synchronization:** Keep `.planning/index.md` synchronized 1:1 with active (`Aktiv in Arbeit`) and pending (`Pending Plans`) plans only (no archive entries).
- **Mandatory Doc-Sync (DoD):** Sync all affected documentation (`docs/*.md`, `README.md`) — or explicitly record `No documentation affected` with rationale — before marking a Plan complete or archiving it.
- **Atomic Commits & Archival:** Separate plan creation, implementation, and ISO calendar-week archival (`.planning/archive/<YYYY>-W<NN>/`) into distinct atomic commits with a clean working tree.

## 🧩 Product vs. Runtime Skills Boundary

- **Product Under Development:** `skills/` contains product skill artifacts (e.g., [skills/planning/SKILL.md](./skills/planning/SKILL.md)) and must not be treated as active runtime instructions unless explicitly invoked for testing.
- **Repo-Local Runtime:** `.agents/skills/` is reserved exclusively for verified repo-local runtime skills (manually promoted snapshots); never symlink `skills/` into `.agents/skills/`.
