# Commit Convention

ARKHE-AUTH follows [Conventional Commits 1.0.0](https://www.conventionalcommits.org/).

## Format
<type>(<scope>): <description>

[optional body]

[optional footer]

## Types

| Type | Emoji | When to use |
|---|---|---|
| `feat` | ✨ | New feature |
| `fix` | 🐛 | Bug fix |
| `docs` | 📚 | Documentation only |
| `style` | 💄 | Formatting, no code change |
| `refactor` | ♻️ | Code restructure, no behavior change |
| `test` | 🧪 | Adding or fixing tests |
| `chore` | 🔧 | Build process, dependencies, tooling |
| `ci` | ⚙️ | CI/CD changes |
| `build` | 📦 | Build system changes |
| `perf` | ⚡ | Performance improvement |
| `security` | 🔒 | Security fix |
| `revert` | ⏪ | Revert previous commit |

## Scopes

| Scope | Area |
|---|---|
| `cli` | launcher.py |
| `crypto` | src/crypto/ |
| `core` | src/core/ |
| `docs` | docs/, README, CHANGELOG |
| `ci` | .github/workflows/ |
| `deps` | Dependencies |
| `legal` | legal/ |
| `forense` | forense/ |
| `pypi` | PyPI publishing |

## Examples

feat(cli): add --json output to verify command
fix(crypto): use constant-time comparison in verify
docs(readme): update installation instructions
ci(workflows): pin all actions to SHA
security(core): rotate GPG keys for release signing
chore(deps): bump cryptography to 51.0.1

## Rules

1. **Description** in lowercase, no period at the end
2. **Max 72 characters** in first line
3. **Body** separated by blank line (optional)
4. **Footer** for breaking changes: `BREAKING CHANGE: description`
5. **GPG signature required** on every commit
6. **Issues referenced** in footer: `Closes #123`

## Forbidden

- ❌ `update file`
- ❌ `fix bug`
- ❌ `changes`
- ❌ `WIP`
- ❌ Commits without type
