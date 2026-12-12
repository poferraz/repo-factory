# Canonical 2026 GitHub Repo Conventions

Stable factory rules applied to every repository stamped by `repo-factory`.

## 1. Community Health & Governance (Always Included)
- `README.md` (light/dark `<picture>` hero banner, status/license/release badges, concise value pitch, 1-command install/quickstart, repo layout)
- `LICENSE` (`MIT` or `Apache-2.0`, selected in Stage 1)
- `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1)
- `CONTRIBUTING.md` (Conventional Commits guide, local checks, PR expectations)
- `SECURITY.md` (private vulnerability reporting instructions — never open public issues for security bugs)
- `.github/ISSUE_TEMPLATE/bug_report.yml` & `feature_request.yml` (structured YAML forms, not markdown)
- `.github/PULL_REQUEST_TEMPLATE.md` & `.github/dependabot.yml`
- `.editorconfig` & `.repolinterrc.json`

## 2. Release Tags, Conventional Commits & Package Tags
- **SemVer & Git tags:** Powered deterministically by Google's `release-please` (`googleapis/release-please-action@v4`) using `release-please-config.json` and `.release-please-manifest.json` (starting at `initial_version`, default `0.1.0`).
- **Commit format:** Require Conventional Commits (`feat:` minor bump, `fix:` patch bump, `feat!:` or `BREAKING CHANGE:` major bump).
- **Package tags & manifests:**
  - `typescript`: `package.json` (`name`, `version`, `description`, `keywords`, `license`, `repository`, optional npm OIDC trusted publishing)
  - `python`: `pyproject.toml` (`[project]` `name`, `version`, `description`, `keywords`, `classifiers`, `urls`, optional PyPI OIDC trusted publishing)
  - `agent-skill`: `SKILL.md` frontmatter (`name`, `description`, `license`)
  - Optional container publishing: GHCR workflow step (`ghcr.io/<owner>/<repo_slug>`) gated by `enable_ghcr: true`
- **Security CI:** `.github/workflows/scorecard.yml` runs OpenSSF Scorecard with `permissions: read-all` at workflow level and minimal job permissions.

## 3. GitHub SEO & Discoverability
- **Description:** Concrete, plain-English one-liner under `160` characters (no buzzwords).
- **Topics:** `5` to `10` lowercase kebab-case tags set via `gh repo edit <owner>/<repo> --add-topic ...`.
- **README above-the-fold:** Theme-aware `<picture>` SVG hero banner -> crisp shields/workflow badges -> 2-sentence pitch -> copy-paste Quickstart.

## 4. Branding & Social Preview (API Limitation)
- Inline hero banners use `assets/banner-light.svg` and `assets/banner-dark.svg` via `<picture>` (`prefers-color-scheme: dark` / `light`).
- `assets/social-preview.svg` (`1280x640`) is generated locally. Because `gh` CLI / GitHub APIs do not support uploading custom social previews programmatically, Stage 4/5 explicitly instructs the user to export a `1280x640` PNG/JPG if needed and upload it under **Settings -> General -> Social preview**.

## 5. Hygiene & Privacy
- Never commit `.env`, API keys, `/Users/...`, `/home/<user>/...`, or `file:///` links.
- Never redistribute full copyrighted third-party texts under an open-source license.
