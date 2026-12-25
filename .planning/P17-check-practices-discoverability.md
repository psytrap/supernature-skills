# P17: Check Project-Level Discoverability of Codified Practices in `supernature`

## Scope
- **Goal:** Ensure `supernature` verifies that every active practice in skill-internal `.agents/supernature.md` has a project-level anchor (`AGENTS.md`, `docs/`, `README.md`, build/lint/test/CI configs, or planning templates) so cold-session agents can discover or hit it during normal coding outside `/supernature`.
- **Non-Goals:** Allowing project files to reference `.agents/supernature.md`, duplicating tool configs into `AGENTS.md`, or modifying `supernature-plan`.
- **Files:**
  - `skills/supernature/SKILL.md`
  - `skills/supernature/references/practices.md` *(once `P07` lands; otherwise sync `scratchpad/practices-draft.md`)*

## Steps
1. Tighten `## 🎯 Practices & Planning` (`skills/supernature/SKILL.md#L24-L26`) so `.agents/supernature.md` serves as an audit index pointing to project-level anchors rather than the sole home of an active practice.
2. Add a discoverability check in `skills/supernature/SKILL.md` (`Workflow` Step 3 or `### 📄 Docs`) flagging any active practice recorded only in `.agents/supernature.md` with no project-level file, config, test, CI, or `AGENTS.md` pointer.
3. Align the minimal `.agents/supernature.md` outline in `practices.md` (or `scratchpad/practices-draft.md` if `P07` is still open) so each active category links to its project-level anchor.
4. Close `P17` by deleting `.planning/P17-check-practices-discoverability.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, `agentskills.io` frontmatter, valid links, and no secrets or personal paths.
- No docs affected (`README.md`, `AGENTS.md`, `CHANGELOG.md`).
