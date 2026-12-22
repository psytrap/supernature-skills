# 🎯 Engineering Practices

## 🔗 Explicit Sources
- **Repository & Planning Rules:** [AGENTS.md](../AGENTS.md) and [.planning/README.md](../.planning/README.md)
- **Versioning & Release Gate:** [CHANGELOG.md](../CHANGELOG.md)
- **Scenario Test Suite:** [tests/scenarios.md](../tests/scenarios.md)

## 🛡️ Verification Checks
- **Frontmatter schema:** `skills/*/SKILL.md` use only `agentskills.io` frontmatter keys (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), stamping version in `metadata.version`.
- **Link & boundary integrity:** Every Markdown link outside code spans resolves on disk, and links inside `skills/<name>/` resolve strictly within `skills/<name>/`.
- **Planning index parity:** `.planning/P*.md` files match `## Open Plans` rows in [.planning/README.md](../.planning/README.md) `1:1`, preserving the bottom `*(next ID)*` row when plans are deleted on close.
