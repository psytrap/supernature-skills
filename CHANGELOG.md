# 📦 Changelog

## 🛡️ Versioning & Release Gate

- **Scheme:** Two-digit weak SemVer `X.Y` paired with annotated Git tags `vX.Y`:
  - `X` (major): Major releases and major milestones.
  - `Y` (minor): Bumped frequently for iterative improvements, new checks, templates, and fixes.
- **Version Stamp:** `metadata.version` in `skills/*/SKILL.md` YAML frontmatter so plain-Git `cp -r` copies carry their installed version. Include a `Migration` note on any release requiring downstream edits beyond `cp -r`.
- **Release Gate:**
  1. Run `/supernature` sanity checks and diff review, plus [tests/scenarios.md](./tests/scenarios.md) on major version bumps (`X`) and releases (on minor bumps `Y`, confirm with the user whether to run scenarios first).
  2. Set `metadata.version` in `skills/*/SKILL.md` and finalize the release entry below.
  3. Commit and create an annotated tag (`git tag -a vX.Y -m "vX.Y"`) only after explicit human approval.

## 🔖 [0.4] — 2027-01-01

- `supernature`: Added `coding idioms/invariants` to practices discovery (`SKILL.md`), requiring confirmed implicit idioms to be anchored in project files or tests rather than only in `.agents/supernature.md`; expanded `### 📄 Docs` to check `paraphrased build/lint/test configs` and verify cold-session anchors for non-lintable invariants (`fitness test, module header, or AGENTS.md`); tightened `Non-Lintable Coding & Error Conventions` trigger in `references/practices.md`.
- `README.md` & Release Gate: Moved `supernature-plan` standalone note into `What It Does`; updated `## 🚀 Install / Update` (`P23`) with `CHANGELOG.md` reference, `metadata.version` CLI check, and post-update `/supernature` refresh guidance for `Migration` notes; clarified minor-bump (`Y`) scenario confirmation in `CHANGELOG.md` and `tests/scenarios.md` (`9/9` scenarios, `11/11` isolated runs passing).

## 🔖 [0.3] — 2026-12-25

- `supernature`: Added on-demand engineering practices catalog (`references/practices.md` across `Problem Framing & Decomposition`, `Design, Boundaries & Decisions`, `Verification & Testing`, and `Delivery, Change & Safety Gates` with selection/routing rules, exclusion filter, and anchor-first `.agents/supernature.md` outline); updated `Workflow` Step 3 to evaluate practices fit against problem, scale, and risk profile (flagging gaps and unnecessary ceremony) and added a `### 📄 Docs` closing offer to evaluate `references/practices.md`.

## 🔖 [0.2] — 2026-12-25

- `supernature`: Marked `.agents/supernature.md` strictly skill-internal (never referenced from project files); broadened practices discovery to include planning files, architecture, work breakdown & delivery workflow, verification, and release, requiring a draft review (`"what is missing or inaccurate"`) before writing `.agents/supernature.md`.
- `supernature-plan`: Added addressable Rolling `PLAN.md` queue template (`references/plan-md.md`) for `/plan <id>`; added `Issue / Investigation` and `Spike / Research` templates to `references/templates.md`; switched `Files:` / `Target Files:` placeholders to nested bullet lists.
- `tests/scenarios.md`: Added Core vs. Planning `Scenario Index` table and `S09` (`Rolling PLAN.md` `/plan <id>` lookup and delete-on-close); verified `9/9` scenarios (`11/11` isolated runs) passing.

## 🔖 [0.1] — Initial Baseline

- `supernature`: Engineering practices discovery (`.agents/supernature.md`), lifecycle hooks, and read-only sanity checks (`Docs`, `Testing & Delivery`, `Diff Review`).
- `supernature-plan`: Standalone planning module supporting `Inline`, `Rolling PLAN.md`, `Structured .planning/` (with `planning-readme.md` and `templates.md` references), and `External Tracker`, wired via fenced `<!-- supernature:start -->` rules in `AGENTS.md`.
