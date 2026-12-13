# 🚀 Release & Integration Contract

Defines catalog versioning, the `main` stability invariant, the release checklist, and the managed `AGENTS.md` trigger contract consumed by `from-scratch-sync`.

---

## 🔢 Catalog Versioning (`vX.Y`)

- **`X` (Breaking):** Changes requiring downstream action beyond copying skill files (for example: skill rename/removal, `AGENTS.md` trigger contract change, or artifact layout/CLI breaking change). Requires a `#### Migration` block in [CHANGELOG.md](../CHANGELOG.md) with numbered steps that can be confirmed one at a time.
- **`Y` (Compatible):** Backward-compatible additions, refinements, or bug fixes requiring no migration steps.
- **No Upstream Frontmatter Versions:** Never add `version:` or `metadata.version` inside `skills/*/SKILL.md` or upstream `VERSION` files. Downstream `from-scratch-sync` records `X.Y-<short-hash>` per installed skill folder.

---

## 🟢 Always-Working `main` Invariant

Downstream repositories sync directly from `HEAD` of `main` (`latest on main`). Keep `main` continuously shippable: every merged commit on `main` must pass all [docs/skill-review.md](./skill-review.md) §4 deterministic checks with a clean working tree.

---

## ✅ Release Checklist

1. Run all deterministic checks from [docs/skill-review.md](./skill-review.md) §4 and verify no `metadata:`/`version:` keys exist in `skills/*/SKILL.md`.
2. Verify every installable skill has a documented `## 🔗 AGENTS.md Trigger` (or `## 🔗 Minimal AGENTS.md Trigger`) section.
3. Move completed `## Unreleased` entries in [CHANGELOG.md](../CHANGELOG.md) into `## vX.Y (YYYY-MM-DD)` grouped by skill; if `X` increased, include a numbered `#### Migration` checklist.
4. Commit the changelog update cleanly (`docs(release): prepare vX.Y`).
5. Create an annotated Git tag: `git tag -a vX.Y -m "Release vX.Y"`.
6. Push `main` and tags (`git push origin main --follow-tags`).

---

## 🔗 Managed `AGENTS.md` Trigger Block

Installable skills that require always-on rules or triggers document them in a short trigger section inside `SKILL.md` (skills needing no trigger state so explicitly). `from-scratch-sync` maintains one managed block inside downstream `AGENTS.md` files:

```markdown
<!-- from-scratch-skills:start -->
...collected snippets for installed skills...
<!-- from-scratch-skills:end -->
```

- **Markers:** `<!-- from-scratch-skills:start -->` and `<!-- from-scratch-skills:end -->`.
- **Ownership:** Only lines inside the markers are managed by `from-scratch-sync`; text outside the markers is never modified, and all writes require explicit user confirmation.
