# 📦 Changelog

Two-part catalog release format `vX.Y`:
- `X` — breaking change requiring downstream migration (layout change, trigger contract shift, skill rename/removal).
- `Y` — backward-compatible addition or fix (no migration required).

Upstream `SKILL.md` frontmatter intentionally carries no version field; installed downstream skills record `X.Y-<short-hash>` in each skill folder's `VERSION` file.

---

## Unreleased

### `from-scratch-planning`
- Renamed from `planning`; standardized flat table index in `.planning/README.md` and minimal 2-line `AGENTS.md` trigger.
- Added opt-in roadmapping convention (`.planning/ROADMAP.md`) and coexistence test.

### `from-scratch-sdlc`
- Renamed from `agentic-sdlc`; documented `AGENTS.md` trigger disposition (none required).

### `from-scratch-baseline`
- Renamed from `agentic-baseline`; documented `AGENTS.md` trigger disposition for Section 5 standing rules.

### `from-scratch-sync`
- Added agent-driven downstream setup and update skill (`VERSION` tracking, `diff` drift backup/merge/dump, breaking `X` migrations, managed `AGENTS.md` trigger block).

---

## Release Template

```markdown
## vX.Y (YYYY-MM-DD)

### `from-scratch-<skill>`
- <Concise summary of added, changed, or fixed behavior.>

#### Migration (Breaking `X` Releases Only)
1. <Single atomic migration step requiring explicit user confirmation before execution.>
2. <Verification command or doc check confirming migration succeeded.>
```
