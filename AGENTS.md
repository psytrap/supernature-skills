# 🧭 Project Rules — supernature-skills

## 🔗 Skill Triggers & Session Hygiene

<!-- supernature-skills:start (managed by supernature-setup) -->
_Ask for "configure supernature" to trigger `supernature-setup`._
- **Plan-first:** invoke `supernature-planning` (`.planning/`) before multi-file/feature/architectural edits; never implement a Plan without an explicit user trigger.
- **Scope-first:** invoke `supernature-scope` when framing an abstract goal or decomposing an initiative into slices.
- **SDLC docs:** invoke `supernature-sdlc` when bootstrapping, auditing, or syncing 5-aspect docs after contract/arch/CI changes.
- **Session hygiene:** atomic edits (`1` primary file/module per step); narrowest deterministic verification per unit (`1` root cause/step); `1`-sentence pre-tool narration, cite paths/symbols, resume without recap; track `3+` step tasks; cap subagent handoffs (`<= ~200` tokens) — invoke `supernature-baseline` for full details or `AGENTS.md` bootstrap/audit.
<!-- supernature-skills:end -->

## 🧩 Product vs. Runtime Skills Boundary

- **Product Under Development:** `skills/` holds product skill artifacts under development (not active runtime instructions unless explicitly invoked for testing).
- **Repo-Local Runtime:** `.agents/skills/` holds verified repo-local thin forwarding shims and guards; never symlink `skills/` into `.agents/skills/`.

## 📜 Repository Contract

- **SSoT order** *(fix stale side immediately)*: (1) empirical checks/tests/CLI state -> (2) [docs/skill-review.md](./docs/skill-review.md), [docs/releasing.md](./docs/releasing.md), [README.md](./README.md) -> (3) [.planning/README.md](./.planning/README.md) & open `P<NN>` Plans -> (4) `skills/`.
- **Hard invariants:** non-destructive defaults (confirm before destructive/history/remote mutations); epistemic honesty (never fabricate outputs/placeholders); offline deterministic tests (zero credentials/network/home paths); no secrets, stdlib-only Python scripts ([docs/skill-review.md](./docs/skill-review.md)) — invoke `supernature-baseline` for full contract details or `AGENTS.md` audit.
- **Canonical commands:** `python3 skills/supernature-planning/scripts/check_plan_index.py --root .`; `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v`; static checks in [docs/skill-review.md](./docs/skill-review.md) §4; Build/Live `N/A`.
