---
name: supernature-setup
description: >-
  Repo-local guard for `supernature-setup` in the upstream `supernature-skills`
  catalog repository: allows local status inspection and `AGENTS.md` trigger
  toggling (`configure supernature`), while blocking downstream vendoring and
  upstream cloning. Use when checking status or configuring `AGENTS.md`
  triggers in this repository.
---

# 🔄 Repo-Local Setup Guard (Upstream Catalog Repo)

This repository is the upstream `supernature-skills` catalog itself:

- **Allowed (`configure supernature`):** Follow the local status/configure fast-path in [skills/supernature-setup/SKILL.md](../../../skills/supernature-setup/SKILL.md) to inspect `.agents/skills/` thin shims + `AGENTS.md` trigger lines and toggle `AGENTS.md` lines after user confirmation.
- **Blocked:** Do **not** clone upstream `main`, vendor `skills/` into `.agents/skills/`, write `VERSION` files, or replace thin forwarding shims.
