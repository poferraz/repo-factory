# 04_release-and-seo - lock release tags, package tags, and SEO

One job: confirm SemVer release wiring, package registry metadata, security CI, and GitHub SEO settings are complete before final verification.

## Inputs
- Working (this run): `../../runs/{slug}/repo-spec.yml`
- Reference (every run): `../../_shared/conventions.md`
- Reference (every run): `../../_shared/flavors.md`

Do NOT load: `../../_shared/brand-presets.md` or `../../_shared/copier-template/`.

## Process
1. Verify `<target_dir>/release-please-config.json` (`release-type` matches flavor) and `<target_dir>/.release-please-manifest.json` (`initial_version`).
2. Verify flavor package tags (`SKILL.md` frontmatter for `agent-skill`, `package.json` `keywords`/`repository` for `typescript`, `pyproject.toml` `keywords`/`classifiers`/`urls` for `python`), plus OIDC / GHCR workflows if enabled.
3. Verify `<target_dir>/.github/workflows/scorecard.yml`, `ci.yml`, `dependabot.yml`, and `<target_dir>/README.md` badges/pitch/quickstart.
4. Prepare the exact `gh repo create` and `gh repo edit --add-topic` commands from `repo-spec.yml`, and note the manual `Settings -> General -> Social preview` upload step for `assets/social-preview.svg` (PNG/JPG `1280x640`, `< 1 MB`).

## Outputs
- Verified release/package configs and prepared `gh` SEO commands (ready for Stage 05)

## Check
User confirms the release workflow, package tags, SEO description, and topic list before running the final verifier.
