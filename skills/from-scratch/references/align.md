# 🟡 Flow C — Repository Audit & Re-Alignment

Bring an existing or drifting codebase into alignment with AI agent constraints **without** forcing a foreign directory template.

## 🔎 Step 1 — Read-Only Reality Mapping

- Inspect executable ground truth first (`Makefile`, `package.json`, `pyproject.toml`, `Cargo.toml`, CI workflows, test runners, source layout).
- Compare reality against `AGENTS.md`/`CLAUDE.md`, `README.md`, `docs/`, and active plan or todo files.

## 🛡️ Step 2 — Five-Constraint Gap Assessment

- **SSoT & Drift:** Contradictions or duplicated rule/setup prose across docs, `AGENTS.md`, configs, and code.
- **Boundary Clarity:** Missing or vague project purpose and explicit non-goals that force fresh agent sessions to guess scope.
- **Context Economy:** Bloated always-on `AGENTS.md` (`> ~100` lines), dead docs, or unpruned completed plans polluting hot context; when `.planning/` is present, check for orphaned/completed open plans, `README.md` index drift, archive links in the open index, or stale `Status:`/`Progress:` metadata.
- **Testing & Staging:** Missing, broken, or network/secret-coupled default tests; mocked-only suites lacking unmocked integration/E2E coverage; or missing pre-release staging checks when software ships or runs outside the dev workspace.
- **Domain Risk Gaps:** Unbounded material risks for this specific domain (e.g., secret/auth boundaries, migrations, release checks) lacking either guardrails or explicit deferral.

## 🎯 Step 3 — Proportional Remediation Plan (Human Gate)

- Report a concise status table (`🟢 Healthy` | `🟡 Drift / Bloat` | `🔴 Missing Guardrail`) citing exact file paths and evidence.
- Propose minimal fixes respecting the repository's existing layout and methods (splitting large cleanups into ordered vertical slices executed via [iterate.md](./iterate.md)), and **wait for explicit user confirmation** before modifying files.
