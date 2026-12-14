# 🔄 Release & Migration Notes

Two-part pseudo-SemVer catalog release format `vX.Y`:
- `X` — major changes.
- `Y` — development iterations.

Any release (`X` or `Y`) may include an optional `#### Migration` block with numbered steps when downstream action beyond copying skill files is required. Upstream `SKILL.md` frontmatter intentionally carries no version field; installed downstream skills record `X.Y-<short-hash>` in each skill folder's `VERSION` file.

---

## Unreleased

_No unreleased changes yet._

---

## v0.2 (2026-12-14)

### `supernature-planning`
- Moved optional roadmapping from a separate `.planning/ROADMAP.md` file into a top `## 🗺️ Roadmap` section inside `.planning/README.md` (if an adopting repository already has `.planning/ROADMAP.md`, merge it into `.planning/README.md` above the open-Plans table and delete `.planning/ROADMAP.md`).
- Compacted `## 🔗 AGENTS.md Trigger` to a unified 1-line flat bullet.

### `supernature-scope`
- Added domain-agnostic two-round goal-framing and deductive detail-decomposition skill (Round 1 Idea Interview -> Round 2 Informed Method Selection via `references/methods.md`; `README.md` primary location, plus existing roadmap/spec skeletons).
- Added a low-ceremony Round 2 fast-path proposing 1 lightweight default for simple, crisp scopes while keeping the 2–3 method trade-off menu for larger or ambiguous initiatives.
- Added a 1-line `## 🔗 AGENTS.md Trigger` routing snippet (`Scope-first`).

### `supernature-sdlc`
- Separated Bootstrap, Audit, and Maintenance modes, distinguished deterministic verification from qualitative code review in Aspect 4, and clarified Security audit/threat-modeling vs. general code review.
- Clarified Aspect 3 to mandate literal coding style (configs + non-automated idioms) and implicit detailed design in code.
- Added a 1-line `## 🔗 AGENTS.md Trigger` routing snippet (`SDLC docs`).
- Updated Audit mode to suggest staging missing or non-trivial aspect docs as follow-up plans/tracked work items before editing.

### `supernature-baseline`
- Separated explicit Bootstrap and Audit modes in §1 and sharpened §5 `Incremental verification` wording.
- Restructured into two explicit top-level parts: Part 1 (Repository Contract) and Part 2 (Standing Session-Hygiene Rules).
- Scoped Part 2 session hygiene to repository `AGENTS.md` (managed block) and added a 1-line `## 🔗 AGENTS.md Trigger` summary referencing `supernature-baseline`.
- Expanded the 1-line `## 🔗 AGENTS.md Trigger` snippet (`Baseline & hygiene`) to emit generic baseline invariants alongside standing session hygiene.
- Updated Audit mode to suggest staging multi-item or non-trivial contract gaps as follow-up plans/tracked work items before editing.

### `supernature-setup`
- Renamed from `supernature-sync` to reflect its role as the catalog's primary setup and update entry point.
- Updated Step 7 to collect 1-line `## 🔗 AGENTS.md Trigger` flat bullets from installed workflow skills (re-run Step 7 on `AGENTS.md` to refresh the managed block).
- Added a unified Step 3 configuration overview (`Skill | Installed (VERSION) | AGENTS.md Line (ON/OFF) | Options`), per-line `AGENTS.md` activation toggles, a local status/configure fast-path (skipping upstream clone), and a portable 1-line `AGENTS.md` header (`_Ask for "configure supernature" to trigger supernature-setup._`) inside the managed block.
- Made the managed `AGENTS.md` block self-contained by placing `## 🔗 Supernature Skills` inside the managed markers.

#### Migration
1. If `.agents/skills/supernature-sync/` exists from `v0.1`, remove it after confirming `.agents/skills/supernature-setup/` is installed with a valid `VERSION` file.
2. Re-run `supernature-setup` Step 7 on `AGENTS.md` to refresh the managed block with `## 🔗 Supernature Skills`, the portable setup note, and the unified 1-line trigger bullets.

---

## v0.1 (2026-12-13)

### `supernature-planning`
- Renamed from `planning`; standardized flat table index in `.planning/README.md` and minimal 2-line `AGENTS.md` trigger.
- Added opt-in roadmapping convention (`.planning/ROADMAP.md`) and coexistence test.

### `supernature-sdlc`
- Renamed from `agentic-sdlc`; documented `AGENTS.md` trigger disposition (none required).

### `supernature-baseline`
- Renamed from `agentic-baseline`; documented `AGENTS.md` trigger disposition for Section 5 standing rules.

### `supernature-sync`
- Added agent-driven downstream setup and update skill (`VERSION` tracking, `diff` drift backup/merge/dump, optional per-release migrations in `migration.md`, managed `AGENTS.md` trigger block).

---

## Release Template

```markdown
## vX.Y (YYYY-MM-DD)

### `supernature-<skill>`
- <Concise summary of added, changed, or fixed behavior.>

#### Migration (Optional — When Downstream Action Is Required)
1. <Single atomic migration step requiring explicit user confirmation before execution.>
2. <Verification command or doc check confirming migration succeeded.>
```
