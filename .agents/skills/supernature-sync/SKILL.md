---
name: supernature-sync
description: >-
  No-op repo-local guard for `supernature-sync` in the upstream
  `supernature-skills` catalog repository. Downstream vendoring does not apply
  here.
---

# 🔄 Repo-Local Sync Skill Guard (No-Op)

This repository is the upstream `supernature-skills` catalog itself. Do **not** run downstream `supernature-sync` vendoring here; repo-local runtime skills are dogfooded via thin forwarding shims under `.agents/skills/`.
