# 🧪 P21 — End-to-End Project Lifecycle Walkthrough Testing for `supernature-*` Skills

## Context

- **Problem:** Deterministic checks (`docs/skill-review.md` §4) and `supernature-planning` unit tests verify static invariants, but they do not test how all four `supernature-*` skills (`supernature-setup`, `supernature-baseline`, `supernature-sdlc`, `supernature-planning`) behave together across a realistic software project lifecycle (bootstrap, contract setup, SDLC docs, feature planning/execution/archival, and upstream drift/migration updates).
- **Scope:** Design and run an end-to-end walkthrough on a disposable synthetic project (e.g., a minimal Python CLI tool under `mktemp -d /tmp/supernature-e2e-XXXXXX`) exercising every skill's triggers, human gates, artifact contracts, SSoT boundaries, and cross-skill interactions, then record friction/defects for follow-up fixes.
- **Non-Goals:**
  - Do not mutate `supernature-skills` product files during the walkthrough itself (file defects as follow-up Plans).
  - Do not dogfood on `supernature-skills` itself (tracked separately in `P12`).
  - Do not build an automated LLM evaluation harness or CI runner.
- **Codebase Anchors:** `skills/supernature-setup/SKILL.md`, `skills/supernature-setup/migration.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-planning/SKILL.md`, `docs/skill-review.md` (§1 Boundary Map & §3 Dry Run protocol), `README.md` (bootstrap prompt).

## Technical Plan & Constraints

- **6-Stage Synthetic Project Lifecycle Walkthrough:**
  1. **Sandbox Init:** Create a fresh Git repo in `mktemp -d /tmp/supernature-e2e-XXXXXX` with a tiny starter CLI (e.g., 1 module + 1 offline unit test) and zero existing `.agents/` or `.planning/` setup.
  2. **Install (`supernature-setup`):** Install skills via the `supernature-setup` flow; verify human-gated skill selection, vendored `.agents/skills/supernature-*/` layout (excluding `tests/`, zero symlinks), `VERSION` (`0.1-<short-hash>`), and managed `AGENTS.md` block (`<!-- supernature-skills:start -->` ... `<!-- supernature-skills:end -->`).
  3. **Repo Contract (`supernature-baseline`):** Bootstrap `AGENTS.md` (SSoT hierarchy, hard invariants, canonical commands, `<= 150` lines, global-vs-repo placement confirmation for Section 5 standing rules) and verify it coexists cleanly with the managed block without duplicating rules.
  4. **Lifecycle Docs (`supernature-sdlc`):** Set up the 5 mandated aspects with human-in-the-loop method selection; verify explicit `N/A` rationale for inapplicable sub-parts (e.g., runtime Operations), explicit **Security** gap notice, zero SSoT duplication against `AGENTS.md`, and zero `.planning/` coupling.
  5. **Feature Cycle (`supernature-planning`):** Create a multi-file Plan `P01` (4-section stateless format, registered in `.planning/README.md`), verify the agent stops before implementation without an explicit trigger, optionally test an inline `## 🗺️ Roadmap` top section in `.planning/README.md`, then execute `P01`, verify Doc-Sync across affected `docs/*.md`, archive `P01` into `.planning/archive/<YYYY>-W<NN>/`, and verify `check_plan_index.py` exits `0`.
  6. **Update, Drift & Migration (`supernature-setup`):** Introduce a deliberate local edit to a vendored `SKILL.md` plus a simulated upstream `v0.2` release containing a `#### Migration` block in `migration.md`; re-run `supernature-setup` and verify self-update-first, `git archive` + `diff` drift detection, backup to `/tmp/supernature-setup-backup-XXXXXX`, human-gated merge/dump, `(0.1, 0.2]` migration confirmation, and preservation of `AGENTS.md` text outside managed markers.
- **Evaluation Criteria (Per `docs/skill-review.md`):**
  - Check for over-triggering, missed human gates, SSoT duplication between `baseline` and `sdlc`, broken relative links or script paths in downstream repos, and unnecessary ceremony bloat.
- **Constraints:**
  - Keep the synthetic repo strictly under `/tmp/` (never committed into this repository) and clean it up after recording findings.
  - Keep all walkthrough checks offline-capable except when explicitly testing the live GitHub bootstrap prompt post-`P18`.
- **Open Design Decisions:**
  1. **Upstream Sync Source:** Run after `P18` publishes `psytrap/supernature-skills` (tests the real `raw.githubusercontent.com` bootstrap prompt) vs. run offline against a local temporary bare clone first.
  2. **Execution Mode:** Run interactively in a fresh agent session (tests genuine LLM trigger/gate behavior) vs. guided step-by-step walkthrough in an active session.
  3. **Findings Persistence:** Report findings in chat and open follow-up Plans only for concrete defects (matching `docs/skill-review.md` pilot convention) vs. commit a reusable walkthrough playbook under `docs/`.

## Implementation Checklist

1. Resolve Open Design Decisions 1–3 with the user.
2. Create the disposable synthetic project under `mktemp -d /tmp/supernature-e2e-XXXXXX` and initialize Git.
3. Execute Stages 2–6 sequentially (`supernature-setup` install -> `supernature-baseline` -> `supernature-sdlc` -> `supernature-planning` create/execute/archive -> `supernature-setup` drift + migration update), recording pass/fail observations at each gate.
4. Compile a concise walkthrough report categorizing findings (**pass**, **bug/defect**, **boundary overlap**, **ceremony/prompt friction**).
5. Open follow-up Plans under `.planning/` for any confirmed skill defects (or record zero defects found) and remove the temporary `/tmp/supernature-e2e-*` directory.
6. Doc-Sync `docs/skill-review.md` if any reusable check or rubric item was added (or record `No documentation affected` with rationale), then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- All 6 lifecycle stages complete with explicit pass/fail evidence recorded for every skill's triggers, human gates, and artifact invariants.
- Inside the synthetic repo at Stage 5: `python3 .agents/skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0`.
- Inside this repo: `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `git status --short` is empty after follow-up Plan creation / archival.
- Temporary `/tmp/supernature-e2e-*` workspace cleaned up after findings are recorded.
- Doc-Sync targets: `docs/skill-review.md` (only if rubric/checks expand), or `No documentation affected` with rationale.
