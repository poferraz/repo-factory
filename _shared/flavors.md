# Supported Repository Flavors

Choose one `flavor` in Stage 1 (`runs/<slug>/repo-spec.yml`). Copier stamps only the matching files.

| Flavor | `release-please` type | Emitted Flavor Files | Package / Discovery Tags | Default CI (`ci.yml`) |
|---|---|---|---|---|
| `agent-skill` | `simple` | `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | `SKILL.md` YAML frontmatter (`name`, `description`, `license`) + `npx skills add <owner>/<repo>` in README | Validates `SKILL.md` frontmatter + repo structure |
| `polyglot` | `simple` | Universal root + `docs/` + `.github/` health & CI | GitHub topics + SemVer release tags (`vX.Y.Z`) + optional GHCR | Checks required health files, JSON validity, hygiene |
| `typescript` | `node` | `package.json`, `src/index.ts` | `package.json` `keywords`, `repository`, `license`, optional npm OIDC publish | `npm install` + TypeScript/test/build gate |
| `python` | `python` | `pyproject.toml`, `src/<pkg>/__init__.py` | `pyproject.toml` `keywords`, `classifiers`, `urls`, optional PyPI OIDC publish | `uv` / `python3` package import & check gate |

## Notes on Optional Registry Publishing
- `enable_oidc_publish: true` adds a `publish` job in `.github/workflows/release-please.yml` triggered when `release_created == 'true'` using OIDC trusted publishing (`id-token: write`) for npm (`typescript`) or PyPI (`python`), with zero long-lived registry tokens.
- `enable_ghcr: true` adds a Docker/OCI build-and-push job targeting `ghcr.io/<owner>/<repo_slug>` on release creation (requires a `Dockerfile` when enabled).
