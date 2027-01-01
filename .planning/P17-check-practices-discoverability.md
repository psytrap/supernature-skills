# P17: Check Project-Level Discoverability of All Codified Practices in `supernature`

## Scope
- **Goal:** Generalize cold-session anchor checks in `supernature` beyond coding idioms/invariants (already covered in `SKILL.md#L26` and `SKILL.md#L35`) so **every** active practice indexed in skill-internal `.agents/supernature.md` is verified to have a project-level anchor (`AGENTS.md`, `docs/`, `README.md`, build/lint/test/CI configs, module headers, or planning templates) discoverable outside `/supernature`.
- **Non-Goals:** Allowing project files to reference `.agents/supernature.md`, duplicating tool configs into `AGENTS.md`, or modifying `supernature-plan` (note: `references/practices.md` already uses an anchor-first `.agents/supernature.md` outline).
- **Files:**
  - `skills/supernature/SKILL.md`

## Steps
1. Tighten `## 🎯 Practices & Planning` (`skills/supernature/SKILL.md#L26`) so `.agents/supernature.md` acts strictly as an audit index pointing to project-level anchors across all active practice categories, not only implicit coding idioms.
2. Add or broaden the discoverability check in `skills/supernature/SKILL.md` (`Workflow` Step 3 or `### 📄 Docs`) to flag any active practice recorded only in `.agents/supernature.md` with no project-level file, config, test, CI, or `AGENTS.md` anchor.
3. Close `P17` by deleting `.planning/P17-check-practices-discoverability.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- No docs affected (`README.md`, `AGENTS.md`, `CHANGELOG.md`).
