# 🚀 Release & Integration Contract

Defines catalog versioning, the `main` stability invariant, the release checklist, and the managed `AGENTS.md` trigger contract consumed by `supernature-setup`.

---

## 🔢 Catalog Versioning (`vX.Y`)

- **Pseudo-SemVer (`vX.Y`):**
  - **`X`:** Major changes.
  - **`Y`:** Development iterations.
- **Optional Per-Release Migrations:** Any release (`X` or `Y`) requiring downstream action beyond copying skill files (for example: skill rename/removal, `AGENTS.md` trigger contract change, or artifact layout/CLI breaking change) includes a `#### Migration` block in [skills/supernature-setup/migration.md](../skills/supernature-setup/migration.md) with numbered steps confirmed one at a time. Releases needing only file sync omit the `#### Migration` block.
- **No Upstream Frontmatter Versions:** Never add `version:` or `metadata.version` inside `skills/*/SKILL.md` or upstream `VERSION` files. Downstream `supernature-setup` records `X.Y-<short-hash>` per installed skill folder.

---

## 🟢 Always-Working `main` Invariant

Downstream repositories sync directly from `HEAD` of `main` (`latest on main`). Keep `main` continuously shippable: every merged commit on `main` must pass all [docs/skill-review.md](./skill-review.md) §4 deterministic checks with a clean working tree.

---

## ✅ Release Checklist

1. Run all deterministic checks from [docs/skill-review.md](./skill-review.md) §4 and verify no `metadata:`/`version:` keys exist in `skills/*/SKILL.md`.
2. Verify every installable skill has a documented `## 🔗 AGENTS.md Trigger` (or `## 🔗 Minimal AGENTS.md Trigger`) section.
3. Move completed `## Unreleased` entries in [skills/supernature-setup/migration.md](../skills/supernature-setup/migration.md) into `## vX.Y (YYYY-MM-DD)` grouped by skill; if downstream action beyond copying skill files is required, include a numbered `#### Migration` checklist.
4. Commit the release notes update cleanly (`docs(release): prepare vX.Y`).
5. Create an annotated Git tag: `git tag -a vX.Y -m "Release vX.Y"`.
6. Push `main` and tags (`git push origin main --follow-tags`).

---

## 🔗 Managed `AGENTS.md` Trigger Block

Installable skills that require always-on rules or triggers document them in a short trigger section inside `SKILL.md` (skills needing no trigger state so explicitly). `supernature-setup` maintains one managed block inside downstream `AGENTS.md` files:

```markdown
<!-- supernature-skills:start -->
...collected snippets for installed skills...
<!-- supernature-skills:end -->
```

- **Markers:** `<!-- supernature-skills:start -->` and `<!-- supernature-skills:end -->`.
- **Ownership:** Only lines inside the markers are managed by `supernature-setup`; text outside the markers is never modified, and all writes require explicit user confirmation.
