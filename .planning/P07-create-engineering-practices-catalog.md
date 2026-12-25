# P07: Create Engineering Practices Catalog for `supernature`

## Scope
- **Goal:** Add a concise, on-demand Engineering Practices Catalog (`skills/supernature/references/practices.md`) so `supernature` can suggest proportional, trade-off-explicit engineering practices when bootstrapping `.agents/supernature.md` or when sanity checks expose gaps—without prescribing a fixed methodology.
- **Open Choices (defaulting to Option 1 on each unless changed before execution):**
  - **Location:**
    1. *(Default)* `skills/supernature/references/practices.md` (travels with `cp -r skills/supernature`, keeps `skills/supernature/` self-contained, and stays out of context until needed).
    2. Split across multiple per-domain files under `skills/supernature/references/`.
  - **`.agents/supernature.md` recording hint:**
    1. *(Default)* Include a 5-line minimal outline at the end of `references/practices.md` showing how agreed practices are recorded concisely in `.agents/supernature.md` without prose bloat.
    2. Omit outline (catalog tables only).
- **Non-Goals:** Turning the catalog into a mandatory checklist, duplicating `supernature-plan` planning levels, or bloating `skills/supernature/SKILL.md`.
- **Files:** `skills/supernature/references/practices.md`, `skills/supernature/SKILL.md`, `README.md`

## Steps
1. Author `skills/supernature/references/practices.md`:
   - In the **intro section**, mandate these four categories as the required practices structure/lenses (covering all four during discovery and codification in `.agents/supernature.md`, marking a category `N/A` explicitly if unused rather than silently omitting it) and instruct the agent to propose only `1–3` proportional options matched to repo scale or sanity-check findings (never dumping the full catalog).
   - Provide compact `Practice | Best For | Trade-Off` tables across those four categories:
     - **Problem Framing & Decomposition** (e.g., Problem-Outcome Brief, Contract-First / I/O Boundaries, Vertical Slicing / Walking Skeleton, Example Mapping, Risk-First Spikes).
     - **Architecture, Boundaries & Decisions** (e.g., Functional Core / Imperative Shell, Ports & Adapters, Design by Contract / Invariants, Lightweight ADRs, Module Boundary Rules, Non-Lintable Coding & Error-Handling Conventions — recording only idioms linters/formatters cannot enforce; reference tool configs for lintable style/naming).
     - **Verification & Testing** (e.g., TDD vs. Verify-After, Unmocked Local Adapter / Container Integration, Golden / Replay Fixtures, Property-Based / Fuzz Testing, Target-Env Staging Smoke Checks).
     - **Delivery, Change & Safety Gates** (e.g., Atomic Trunk Increments, Dry-Run Defaults & Explicit Live Flags, Artifact / Bundle Allowlists & Rollback Runbooks, Trust-Boundary & Dependency Pinning).
   - Include a minimal `.agents/supernature.md` recording hint at the end aligned with those four categories.
2. Link `` `[references/practices.md](./references/practices.md)` `` from `skills/supernature/SKILL.md` (`## 🎯 Practices & Planning` and `Workflow` Step 3 practices-fit evaluation) so it loads on demand when proposing or refining practices.
3. Update `README.md` (`## 📂 Repository Layout`) to list `skills/supernature/references/practices.md`.
4. Run `supernature` diff/sanity checks, then close `P07` by deleting `.planning/P07-create-engineering-practices-catalog.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder.
- Hygiene check (no secrets or personal paths), method-agnostic tone (`propose 1–3 proportional options with trade-offs`), and `README.md` layout sync.
