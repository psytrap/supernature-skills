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

## 🎯 Ordered Source of Truth (SSoT)

When artifacts disagree, surface the discrepancy and fix the stale side immediately:
1. Empirical ground truth (deterministic checks, unit tests, actual CLI/file state).
2. Specification, review, and release contracts ([docs/skill-review.md](./docs/skill-review.md), [docs/releasing.md](./docs/releasing.md), [README.md](./README.md)).
3. Active work-tracking artifacts ([.planning/README.md](./.planning/README.md) and open `P<NN>` Plans).
4. Product skill prose and scripts (`skills/`).

## 🛡️ Hard Repository Invariants

- **Non-destructive defaults:** Prefer read-only or dry-run paths; require explicit human confirmation before destructive filesystem, history-rewrite, or remote mutations.
- **Epistemic honesty:** Separate verified command outputs from hypotheses; never fabricate test results or silent placeholders.
- **Deterministic offline baseline:** All verification scripts and unit tests must pass offline with zero credentials, external network, or user-specific paths.
- **Secrets & dependencies:** Never commit secrets, tokens, or personal home paths; scripts under `skills/` are stdlib-only Python with zero third-party runtime dependencies (see [docs/skill-review.md](./docs/skill-review.md)).

## ⚙️ Canonical Commands

- **Plan Index Parity:** `python3 skills/supernature-planning/scripts/check_plan_index.py --root .`
- **Offline Unit Suite:** `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v`
- **Catalog Static Checks:** Run all checks in [docs/skill-review.md](./docs/skill-review.md) §4.
- **Build / Live Integration:** `N/A` (static Markdown skill catalog and stdlib Python scripts).
