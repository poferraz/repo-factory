# 01_frame - lock repo spec before stamping

One job: turn the user's request into a complete, validated parameter file at `runs/{slug}/repo-spec.yml`.

## Inputs
- Reference (every run): `../../_shared/conventions.md`
- Reference (every run): `../../_shared/flavors.md`
- Reference (every run): `../../_templates/repo-spec.yml`

Do NOT load: `../../_shared/copier-template/`, other stages, or `../../_shared/brand-presets.md`.

## Process
1. Ask only for missing decisions: target directory (`target_dir`), `repo_slug`, `flavor` (`agent-skill`, `polyglot`, `typescript`, `python`), `display_name`, `tagline`, `description` (`<= 160` chars), `5` to `10` kebab-case topics (`topics_csv`), `license_type` (`MIT` or `Apache-2.0`), `brand_preset`, `visibility`, and whether `enable_oidc_publish` or `enable_ghcr` applies.
2. Copy `../../_templates/repo-spec.yml` to `../../runs/{slug}/repo-spec.yml` and fill every field.
3. Confirm `repo_slug` is kebab-case, `description` is `<= 160` characters, and `topics_csv` contains `5` to `10` lowercase kebab-case tags.

## Outputs
- `repo-spec.yml` -> `../../runs/{slug}/repo-spec.yml`

## Check
Present the filled `runs/{slug}/repo-spec.yml` summary to the user and stop until they confirm the flavor, SEO description/topics, and target directory.
