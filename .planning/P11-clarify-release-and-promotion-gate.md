# 🚀 P11 — Clarify Release & Environment Promotion Gate

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Make the **Release & Environment Promotion** path explicit and method-agnostic across [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (plus its `1:1` shim [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md)), [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md), [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md), and [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md) (syncing [README.md](../README.md) and [docs/design-and-validation.md](../docs/design-and-validation.md)) so shipping a release, publishing artifacts, or promoting to staging/production is explicitly routed and human-gated rather than stopping implicitly at *"commit-ready state"*.
- **Cut-Line (Out of Scope):**
  - Do **not** add a separate `references/release.md` file (keep progressive Layer-2 workflow routing compact inside `iterate.md` as an optional on-release gate, `<= +7` net lines).
  - Never mandate a specific versioning scheme (e.g., SemVer), branching strategy, CI/CD vendor, or multi-stage SaaS server pipeline (`staging -> prod`); explicitly allow `N/A` for local-only repositories with no external release or deployment target.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Gap Addressed:** `initiate.md` (`#L22–23`, `#L38`) defines pre-release staging checks and release boundaries at bootstrap, and `SKILL.md` (`#L20`) / `iterate.md` (`#L32`) require human approval before touching shared environments or release targets, yet `SKILL.md` does not route release/promotion requests and `iterate.md` stops at Step 4 (*"clean, commit-ready state"*).
- **Method-Agnostic Release Model (`4` Lifecycle Touchpoints):**
  1. **Entry Routing (`SKILL.md` + `1:1` `.agents/skills/from-scratch/SKILL.md` shim):** Mention release/promotion gating in frontmatter `description` and explicitly route requests to cut a release, publish artifacts, or promote to staging/production environments to [references/iterate.md](../skills/from-scratch/references/iterate.md) (`Step 5 — Release & Environment Promotion Gate`). Coordinate cleanly with `P10` routing headings if `P10` lands first.
  2. **Bootstrap Capture (`references/initiate.md` Stage 2 & Stage 3):** When a project ships packages, cuts versioned tags, deploys services, or flashes hardware targets, capture its **release & promotion procedure** alongside pre-release staging checks and record gated release/promotion commands in `AGENTS.md` (explicitly `N/A` when local-only).
  3. **On-Demand Promotion Loop (`references/iterate.md` Step 5, invoked only when releasing/promoting):** Keep routine increments closing at Step 4 (*commit-ready state*), and add **`## 🚀 Step 5 — Release & Environment Promotion Gate (When Shipping)`** enforcing three universal AI-agent constraints regardless of delivery mechanism:
     - **Deterministic Pre-Flight Verification:** Confirm a clean working tree (`git status`) and run the full offline multi-tier suite plus all local pre-release staging/package/artifact checks on the exact commit being promoted — never rely on stale earlier runs.
     - **Hard Human Promotion Gate:** Present verified pre-flight outputs, target version/environment/artifact, exact commands to execute, and rollback/recovery path; **pause for explicit human approval** before creating/pushing release tags, publishing to registries, deploying to shared staging/production, or mutating external targets.
     - **Controlled Promotion, Target Health Check & Truth Sync:** Execute only the approved promotion steps, run post-promotion smoke/health verification (separating verified target signals from checks only humans/external monitors can observe), and sync enduring release metadata (`CHANGELOG`, version manifests, docs, or tracker state) in the same flow.
  4. **Drift Audit (`references/align.md` Step 2):** When auditing a repo that ships packages, tags releases, or deploys environments, flag undocumented or ungated release/promotion commands in `AGENTS.md` or release scripts.
- **Trade-Off:** Embedding Step 5 inside `iterate.md` adds `~6–7` lines (`35 -> ~42` lines, well inside the `<= 90`-line cap) while avoiding extra file fragmentation and handling seamlessly the common case where a user asks to ship immediately after closing Step 4.

## 📋 3. Ordered Atomic Steps

1. Update [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) frontmatter `description` and `🔵 Iterate` routing bullet to include cutting releases / promoting to staging or production targets, and mirror the exact frontmatter `1:1` in [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md).
2. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) (`Stage 2` items `2–3` and `Stage 3` `AGENTS.md` command list) so projects with external delivery targets record gated release/promotion commands (`N/A` when local-only).
3. Add `## 🚀 Step 5 — Release & Environment Promotion Gate (When Shipping)` to [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) covering deterministic pre-flight verification, hard human promotion approval, post-promotion target health verification, and release truth sync.
4. Update [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md) (`Step 2` `Testing & Staging` / `Domain Risk Gaps`) to flag undocumented or ungated release/promotion procedures when a repo ships or deploys software.
5. Sync lifecycle summaries in [README.md](../README.md) and [docs/design-and-validation.md](../docs/design-and-validation.md) to reflect release and promotion gating in `iterate.md`, and run `python3 scripts/verify_skill.py --root .`.
6. Close `P11`: delete `.planning/P11-clarify-release-and-promotion-gate.md`, remove its row from [.planning/README.md](./README.md) (preserving other open plans), re-run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`, `1:1` frontmatter shim parity, zero forbidden tokens, line caps `SKILL.md <= 75` and `references/*.md <= 90`, `7/7` offline unit tests pass)
  - `wc -l skills/from-scratch/SKILL.md skills/from-scratch/references/*.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md), [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md), [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md), [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md), [README.md](../README.md), [docs/design-and-validation.md](../docs/design-and-validation.md), [.planning/README.md](./README.md).
