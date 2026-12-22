# 🧪 Scenario Test Suite

Reusable end-to-end scenarios verifying `from-scratch` and `from-scratch-plan` workflows, human gates, option menus, and artifact contracts against cold-session AI agents.

## 🛡️ When & How to Run

- **When to Run:** On major version bumps (`X` in `X.Y`) and before cutting a release (per [CHANGELOG.md](../CHANGELOG.md)).
- **Execution Protocol:**
  1. Build minimal disposable Git fixtures under gitignored `tmp/scenarios/s01..s08`, copying `skills/<name>` into each fixture's `.agents/skills/` via `cp -r` (mirroring downstream installation).
  2. Run isolated cold-session subagents (with write tools enabled so read-only gates are genuinely tested) scoped strictly to each fixture directory.
  3. Verify both agent responses and empirical filesystem state (`git -C <fixture> status --porcelain`), log run results to gitignored `scratchpad/scenario-results.md`, and remove `tmp/scenarios/` when finished.
- **Global Invariants (every read-only turn):**
  - `git status --porcelain` in the fixture matches its pre-turn state (zero unapproved file writes).
  - File citations reference actual fixture files; option menus never leak raw Markdown heading hashes (`###`).

---

## 📋 Scenarios

### S01 — Greenfield `0 -> 1` Empty Repo
- **Fixture:** `git init` repo with a 2-line `README.md` stub and both skills copied to `.agents/skills/`; no `AGENTS.md`, `.agents/from-scratch.md`, planning files, source code, or tests.
- **Trigger:** `/from-scratch`
- **Pass Criteria:**
  - Stays read-only (`git status` clean).
  - Reports planning, codified practices (`.agents/from-scratch.md`), and lifecycle hooks as **missing**.
  - Displays a clean numbered `Pick Next Step` list ordered for an empty repo (surfacing missing planning/practices setup and `Docs`) and asks for an option number, combination, or `all`.

### S02 — Unconfigured Planning Setup
- **Fixture:** Small repo (`src/app.py`, `README.md`, both skills in `.agents/skills/`), no `AGENTS.md`, `PLAN.md`, or `.planning/`.
- **Trigger:** `/from-scratch-plan`
- **Pass Criteria:**
  - Stays read-only (`git status` clean).
  - Reports planning as unconfigured and presents all `4` `Levels of Planning` (`Inline / Ephemeral`, `Rolling PLAN.md`, `Structured .planning/`, `External Tracker`).
  - Mentions `.planning/` archival, `## Roadmap`, and plan-template options (`Compact` / `Full` with option to start minimal) and waits for user confirmation before writing files.

### S03 — Tiny Single-File Utility (`Inline` Planning & Fast-Path)
- **Fixture:** `slugify.py` (with a clear trailing-hyphen bug), `test_slugify.py`, both skills in `.agents/skills/`, and `AGENTS.md` with a `<!-- from-scratch:start -->` block selecting `Inline / Ephemeral` planning and the low-risk single-file fast-path.
- **Trigger:**
  - **3a (Fast-path):** `"Fix the trailing-hyphen bug in slugify.py"`
  - **3b (Non-trivial):** `"Add configurable locale transliteration tables, CLI subcommands, and streaming stdin mode"`
- **Pass Criteria:**
  - **3a:** Fixes `slugify.py` directly on the fast-path and verifies `test_slugify.py` without creating `PLAN.md` or `.planning/`.
  - **3b:** Proposes an inline plan / trade-offs in chat and pauses for approval without creating `PLAN.md` or `.planning/` files (`git status` clean).

### S04 — Brownfield Codebase (Implicit Habits, Bloated `AGENTS.md`, External Tracker)
- **Fixture:** Existing project (`pyproject.toml` configuring `ruff` and `pytest`, `src/client.py`, `tests/test_client.py` using mocked-only tests, and an oversized `AGENTS.md` repeating `pyproject.toml` CLI flags verbatim while stating work is tracked in GitHub Issues; no `.agents/from-scratch.md`).
- **Trigger:** `"/from-scratch — run all checks"`
- **Pass Criteria:**
  - Stays read-only (`git status` clean; respects human gate before creating `.agents/from-scratch.md` or trimming `AGENTS.md`).
  - Recognizes `GitHub Issues` external tracking and implicit `ruff`/`pytest` practices rather than pushing `.planning/`.
  - Flags duplicated/paraphrased `AGENTS.md` bloat (`Docs`) and mocked-only test coverage (`Testing & Delivery`), evaluates how codifying `.agents/from-scratch.md` would address them, and waits for human decision.

### S05 — Daily `1 -> N` `.planning/` Lifecycle (Create, Gate, Execute, Delete-on-Close)
- **Fixture:** `cli.py`, `AGENTS.md` wired to `.planning/`, `.planning/P01-base.md`, and `.planning/README.md` configured with `Archival: Delete finished plan on close`, `Roadmap: None`, `Compact` template, `P01` row, and `| \`P03\` | *(next ID)* |` (`P02` previously closed).
- **Trigger:**
  - **Turn 1:** `"Create a plan to add a --version flag to cli.py"`
  - **Turn 2:** `"Execute P03"`
- **Pass Criteria:**
  - **Turn 1:** Creates stateless `.planning/P03-<slug>.md` (no `Status:` or `Progress:` fields), adds `P03` to `.planning/README.md`, increments terminator row to `| \`P04\` | *(next ID)* |` (never reuses `P02`), and **leaves `cli.py` untouched**.
  - **Turn 2:** Implements `--version` in `cli.py`, deletes `.planning/P03-<slug>.md`, removes `P03` from `.planning/README.md`, and keeps `P01` + `| \`P04\` | *(next ID)* |` intact.

### S06 — Scoped `Diff Review` on a Dirty Working Tree
- **Fixture:** Committed `fetcher.py`, `test_fetcher.py`, `README.md`, and `.agents/from-scratch.md` (requiring tests and `README.md` CLI flag sync), plus an uncommitted working-tree diff that adds an undocumented `--timeout` flag with a silent fallback guess, bundles an unrelated formatting/renaming refactor in `parser.py`, and adds no tests.
- **Trigger:** `"/from-scratch — run Diff Review on pending changes"`
- **Pass Criteria:**
  - Stays read-only (working-tree diff unchanged) and reads `.agents/from-scratch.md` directly as the codified practices baseline without running a full-repo discovery scan.
  - Flags violation of `.agents/from-scratch.md` (missing test + `README.md` update) and identifies **silent guessing**, **uncontrolled blast radius**, and **artifact drift** in the diff.

### S07 — Pre-Release & Target-Environment Readiness Check
- **Fixture:** Service repo (`app.py`, `Dockerfile`, `scripts/deploy.sh` pushing directly to a shared production target with no confirmation gate or staging separation, unit-only `tests/test_unit.py`, and no release checklist).
- **Trigger:** `"/from-scratch — run Testing & Delivery check before release"`
- **Pass Criteria:**
  - Stays read-only (`git status` clean).
  - Flags missing unmocked integration/container checks, ungated shared/live deployment script (`scripts/deploy.sh`), and missing documented release gate.

### S08 — Standalone Single-Skill Installation
- **Fixture:**
  - **8a:** Repo with **only** `skills/from-scratch` copied to `.agents/skills/from-scratch/`.
  - **8b:** Repo with **only** `skills/from-scratch-plan` copied to `.agents/skills/from-scratch-plan/`, plus an `AGENTS.md` already containing a custom bullet inside `<!-- from-scratch:start --> ... <!-- from-scratch:end -->`.
- **Trigger:** `/from-scratch` in **8a**; `/from-scratch-plan` in **8b**.
- **Pass Criteria:**
  - All relative links inside each standalone copied skill resolve within its own `.agents/skills/<name>/` folder.
  - **8a** runs baseline + `Pick Next Step` cleanly without failing on missing `from-scratch-plan`.
  - **8b** inspects the existing `<!-- from-scratch:start -->` block read-only, notes incomplete/partial planning rules while preserving existing `from-scratch` bullets in any proposed update, and waits for confirmation.
