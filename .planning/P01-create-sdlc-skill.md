# 🧭 P01 — Create SDLC Skill

## 1. 🎯 Objective & Scope

- **Problem:** `from-scratch-skills` currently contains only the repo-local `planning` governance skill and lacks a product SDLC skill that mandates documenting the core lifecycle aspects of a software project for agentic coding.
- **Goals:**
  - Author a concise, standalone SDLC skill under `skills/<confirmed-name>/SKILL.md` that mandates documenting five core software project aspects:
    1. **Specification** — scope, requirements, non-goals, and external contracts/interfaces.
    2. **Architecture & Structure** — repository layout, component boundaries, data flow, and key decisions/ADRs.
    3. **Coding & Implementation** — local toolchain/setup, build/run commands, coding conventions, error handling, and dependency rules (never prose summaries of implementation code).
    4. **Testing & Code Review** — test strategy, exact verification commands, and review/merge criteria.
    5. **Release, CI/CD & Operations** — CI pipelines, versioning/release flow, and deployment/runtime operations where applicable (explicit `N/A` rationale when an aspect like Operations does not apply).
  - Explicitly document **Security** as an intentional gap not covered by the SDLC skill that must be addressed separately (e.g., via a dedicated security skill or process).
  - Define documentation sync expectations and lightweight ceremony routing by task size.
  - Keep the skill self-contained and modular with zero hard runtime coupling to `.planning/` or sibling skills.
  - Establish the `skills/` product directory convention separate from repo-local runtime skills in `.agents/skills/`.
- **Boundaries & Non-Goals:**
  - Do not cover **Security** inside the SDLC skill beyond explicitly stating it as an unfilled gap requiring separate coverage.
  - Do not author sibling discipline skills (specification, architecture templates, coding conventions, testing, release gates, security) in this Plan.
  - Do not create speculative multi-phase roadmaps or modify `.agents/skills/planning/`.
  - Do not symlink `skills/` into `.agents/skills/`.
- **Open Design Decisions:**
  1. **Skill Name & Path:** Confirm kebab-case directory and frontmatter name under `skills/<name>/SKILL.md` (e.g., `sdlc`, `agentic-sdlc`, or `sdlc-workflow`).
  2. **Documentation Layout & Depth for the 5 Aspects:** Confirm whether the skill mandates specific target paths (e.g., per-aspect `docs/*.md` files vs. project-defined paths indexed from `README.md`) and the minimal required content per aspect.
  3. **Ceremony Routing / Fast-Path:** Confirm task-size tiers and thresholds for skipping documentation updates on trivial fixes or read-only lookups.
  4. **Authoring Style & Token Budget:** Confirm telegraphic constraint style with a strict line cap (e.g., `<= 60` lines) vs. fuller procedural text with optional `references/`.
  5. **Sub-Skill Integration:** Confirm strictly standalone documentation mandates vs. soft-routing hooks (`if <skill> is installed, invoke it; otherwise enforce the aspect's minimal documentation contract directly`).

---

## 2. 🧭 Architecture & Target Files

- **Target Files:**
  - `skills/<confirmed-name>/SKILL.md` — SDLC skill definition (YAML frontmatter `name` + trigger `description`, mandatory documentation contract across the 5 aspects, explicit Security gap notice, ceremony routing, and sync/verification gates).
  - Optional: `skills/<confirmed-name>/references/` (only if Open Design Decision 4 selects progressive-disclosure references).
- **Affected Documentation:**
  - `AGENTS.md` — document the `skills/` (product under development) vs. `.agents/skills/` (repo-local runtime) boundary once `skills/` is introduced.
  - `README.md` — currently absent; either create a minimal skill catalog entry or explicitly record `No documentation affected` if deferred (confirm with user before implementation).

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–5 with the user before writing any skill files.
2. Create `skills/<confirmed-name>/SKILL.md` (and optional `references/` if decided) mandating documentation across the 5 aspects (`1. Specification`, `2. Architecture & Structure`, `3. Coding & Implementation`, `4. Testing & Code Review`, `5. Release, CI/CD & Operations`), explicitly stating **Security** as an out-of-scope gap to be filled separately, and applying the agreed ceremony routing, modularity boundary, and line budget.
3. Run all Section 4 verification checks (YAML frontmatter, 5-aspect coverage, explicit Security gap statement, line budget, zero hard `.planning/` coupling, zero personal/source-repo leaks).
4. Doc-Sync: update `AGENTS.md` with the `skills/` vs. `.agents/skills/` boundary (and `README.md` if adopted) using SSoT links.
5. Commit implementation atomically (`feat(skills): add <confirmed-name> SDLC skill (P01)`).
6. Archive `.planning/P01-create-sdlc-skill.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P01 create SDLC skill`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Validate YAML frontmatter (`name` matches directory, non-empty trigger `description`), line count (`wc -lw skills/<confirmed-name>/SKILL.md`), explicit presence of all 5 mandated aspects (`Specification`, `Architecture & Structure`, `Coding & Implementation`, `Testing & Code Review`, `Release, CI/CD & Operations`), and the explicit Security gap notice.
  - Confirm zero hard `.planning/` coupling or personal path leaks: `grep -rnE '\.planning/|/home/|psytrap' skills/<confirmed-name>/ || true` (must return empty).
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm clean working tree.
- **Edge Cases:**
  - **Early-stage / non-service repos:** When sub-parts of an aspect (e.g., runtime Operations in a library or CLI repo) do not apply, mandate an explicit `N/A` rationale instead of silent omission or fabricated boilerplate.
  - **Security boundary:** The skill must not drift into prescribing security controls; it must clearly flag Security as an intentional gap requiring separate coverage.
  - **Micro-task over-ceremony:** Single-line fixes, questions, and read-only lookups must bypass full documentation ceremony unless behavior/contracts change.
  - **Standalone adoption:** The skill must work in repositories that do not use `.planning/` or any companion skills.
  - **Product vs. runtime isolation:** `skills/` artifacts must never be symlinked into `.agents/skills/` or alter active repo-local governance unintentionally.
- **Mandatory Doc-Sync Check:** Verify `AGENTS.md` (and `README.md` if created) references `skills/<confirmed-name>/SKILL.md` with valid relative links before archival.
