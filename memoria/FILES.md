# File Structure Convention

Every file in ARKHE-AUTH has a specific place. This document defines where each file goes and why.

## Root Files (alphabetical)

| Order | File | Purpose |
|---|---|---|
| 1 | `README.md` | Entry point, what the project is |
| 2 | `LICENSE` | Legal license |
| 3 | `CONTRIBUTING.md` | How to contribute |
| 4 | `CODE_OF_CONDUCT.md` | Community standards |
| 5 | `GOVERNANCE.md` | Decision-making process |
| 6 | `MAINTAINERS.md` | Who maintains |
| 7 | `CONTRIBUTORS.md` | Who contributed |
| 8 | `SUPPORT.md` | Where to get help |
| 9 | `ROADMAP.md` | Future plans |
| 10 | `CHANGELOG.md` | Version history |
| 11 | `SECURITY.md` | Vulnerability reporting |
| 12 | `CITATION.cff` | How to cite |
| 13 | `COMMITS.md` | Commit convention |
| 14 | `FILES.md` | This file |
| 15 | `pyproject.toml` | Package configuration |
| 16 | `requirements.txt` | Dependencies |
| 17 | `launcher.py` | CLI entry point |
| 18 | `.gitignore` | Git exclusions |
| 19 | `.bestpractices.json` | OpenSSF answers |

## Directories

| Directory | Purpose |
|---|---|
| `.github/` | GitHub-specific files (workflows, templates, CODEOWNERS) |
| `docs/` | Documentation and GitHub Pages site |
| `src/` | Source code (crypto, core) |
| `tests/` | Test suite |
| `legal/` | Legal documents (constitution, NDA) |
| `forense/` | Forensic reports and manifests |
| `fuzzers/` | Fuzzing targets |
| `build-out/` | Build artifacts (empty, .gitkeep) |

## Naming Rules

| Type | Convention | Example |
|---|---|---|
| Python modules | `snake_case.py` | `pqc_vault.py` |
| Python classes | `PascalCase` | `ArkheDAO` |
| Solidity contracts | `PascalCase.sol` | `ArkheDAO.sol` |
| Markdown docs | `UPPERCASE.md` | `CONTRIBUTING.md` |
| Workflows | `kebab-case.yml` | `guardian-01-opsec.yml` |
| Tests | `test_<module>.py` | `test_pqc.py` |
| Config files | `kebab-case.json` | `.bestpractices.json` |

## Rules

1. **Root files alphabetical** (except README first)
2. **Directories lowercase**
3. **No spaces in filenames** (use hyphens)
4. **No uppercase in file extensions**
5. **Every directory has a purpose** documented here
6. **Every new file must be added to this list**

## Adding New Files

Before creating a new file, ask:
1. Does it fit in an existing directory?
2. Does it follow the naming convention?
3. Is it documented here?

If not, update this file in the same commit.

## scripts/

Utility scripts that are NOT part of the package. They are run manually by maintainers:

| File | Purpose |
|---|---|
| `scripts/check_merkle.py` | Verify Merkle tree hashes |
| `scripts/connect_audit.py` | Connect to audit log |
| `scripts/final_audit.py` | Run final audit |
| `scripts/fuzz_sign.py` | Fuzz signature verification |
| `scripts/make_trace.py` | Generate traceability manifest |
| `scripts/save_audit.py` | Save audit results |
| `scripts/update_version.py` | Bump version in pyproject.toml |
| `scripts/verify_audit.py` | Verify audit integrity |
| `scripts/verify_final.py` | Final verification |

Scripts in this directory are **excluded from the PyPI package** (not in `packages` or `py-modules`).
