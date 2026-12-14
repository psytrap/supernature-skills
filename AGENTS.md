# 🧭 Project Rules — supernature-skills

## 📋 Planning & Execution Governance

- Before multi-file edits, features, or architectural changes, invoke the `supernature-planning` skill ([skills/supernature-planning/SKILL.md](./skills/supernature-planning/SKILL.md), loaded via `.agents/skills/supernature-planning/SKILL.md`) and manage plans under `.planning/`.
- Never implement a Plan without an explicit user trigger.

## 🧩 Product vs. Runtime Skills Boundary

- **Product Under Development:** `skills/` contains product skill artifacts and must not be treated as active runtime instructions unless explicitly invoked for testing (exception: `supernature-planning`, `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` are dogfooded directly via thin forwarding shims under `.agents/skills/`; `.agents/skills/supernature-setup/` is a no-op guard).
- **Repo-Local Runtime:** `.agents/skills/` holds verified repo-local runtime skills or thin forwarding shims; never symlink `skills/` into `.agents/skills/`.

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
- **Catalog Static Checks:** See [docs/skill-review.md](./docs/skill-review.md) §4 (size overview, leak grep, `.planning/` coupling grep, symlink check).
- **Build / Live Integration:** `N/A` (static Markdown skill catalog and stdlib Python scripts).
