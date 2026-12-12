---
name: repo-factory
description: Use when creating or updating standardized GitHub repos via a 5-stage ICM pipeline wrapping Copier, release-please, Scorecard, SEO, and verification.
license: MIT
compatibility: Requires Python 3.11+, Git, authenticated gh CLI, and uv/uvx for Copier 9.
metadata:
  author: Paulo Ferraz (poferraz)
  version: "1.0.0"
  tags: [github, scaffolding, icm, copier, release-please]
---

# Repo Factory

Scaffold, brand, release-wire, and verify standardized GitHub repositories using a **5-stage Interpretable Context Methodology (ICM) Pipeline** (`stages/01_frame` through `05_verify-and-publish`) backed by `uvx copier`, `release-please`, `gh` CLI, and `_tools/verify_repo.py`.

## Purpose

Give an agent one repeatable, low-context procedure to create new GitHub repositories (`agent-skill`, `polyglot`, `typescript`, or `python`) with uniform structure, SemVer release tags, package tags, GitHub SEO, light/dark SVG branding, and deterministic verification.

Use this skill when creating a new standardized repository or updating an existing Copier-stamped repo via `uvx copier update`. Do **not** use it to write an application's internal business logic or modify unrelated existing codebases without a `.copier-answers.yml` anchor.

## Prerequisites

- **Python 3.11+** (runs `_tools/links.py` and `_tools/verify_repo.py` with stdlib only)
- **Git** and **`gh` CLI** authenticated with `repo` and `workflow` scopes (`gh auth status`)
- **`uv` / `uvx`** installed (`uvx copier --version`) to execute Copier 9 without global pollution
- **Optional:** Node/`npx` for running `npx --yes repolinter lint <target-repo>`

## Instructions

Enforce two rules on every run:
1. **Load only the active stage:** Read [CONTEXT.md](CONTEXT.md) to locate the current stage, then read **only** that stage's `CONTEXT.md` and its listed `Reference` files. **Never** read `_shared/copier-template/` into chat context; let `uvx copier` stamp it.
2. **Stop at every check gate:** Each stage ends with human review or a deterministic `check.md` (`pass` / `fail: <why>`). Never push or run `gh repo create` without explicit user approval at Stage 5.

| Stage | Contract | Output & Check Gate |
|---|---|---|
| 1. Frame | [stages/01_frame/CONTEXT.md](stages/01_frame/CONTEXT.md) | `<run-dir>/repo-spec.yml` from [repo-spec.yml](_templates/repo-spec.yml) -> human confirms spec |
| 2. Scaffold | [stages/02_scaffold/CONTEXT.md](stages/02_scaffold/CONTEXT.md) | `<target-repo>/` + `.copier-answers.yml` -> human inspects tree |
| 3. Brand | [stages/03_brand/CONTEXT.md](stages/03_brand/CONTEXT.md) | `<target-repo>` light/dark SVGs + `<picture>` in README -> contrast + human check |
| 4. Release & SEO | [stages/04_release-and-seo/CONTEXT.md](stages/04_release-and-seo/CONTEXT.md) | `release-please` + package tags + `gh` SEO commands -> human check |
| 5. Verify & Publish | [stages/05_verify-and-publish/CONTEXT.md](stages/05_verify-and-publish/CONTEXT.md) | `<run-dir>/check.md` (`pass`) -> Pre-Push Gate -> `gh repo create --public --source=. --remote=origin --push` + `gh repo edit --add-topic ...` |

### Updating an Existing Stamped Repo

1. Run `uvx copier update` inside `<target-repo>` to pull upstream template changes via 3-way Git merge.
2. Resolve any standard Git conflict markers or `.rej` files if local edits overlap template updates.
3. Re-run `python3 -I _tools/verify_repo.py <target-repo>` and confirm `pass` before committing.

For workspace maintenance or extending factory templates, see [AGENTS.md](AGENTS.md) and [runs/README.md](runs/README.md).

## Examples

### Prompt Variations (User Requests)

- **New agent skill repo:** *"Create a standardized GitHub repo for my new agent skill `prompt-audit` with Swiss proof-sheet branding and MIT license."*
- **New Python CLI package:** *"Scaffold a public Python CLI repo `trace-diff` using `repo-factory` with PyPI OIDC trusted publishing and release-please tags."*
- **New TypeScript package:** *"Set up a standardized TypeScript repo with `avionics` branding, npm keywords, OpenSSF Scorecard, and 8 GitHub SEO topics."*
- **Upgrade an existing stamped repo:** *"Update `my-skill` to the latest `repo-factory` template and verify all checks still pass before I commit."*

### CLI Usage

```bash
# Stamp a repo from a Stage 1 spec file and run the outside-judge verifier
uvx copier copy --defaults --data-file runs/my-skill/repo-spec.yml \
  _shared/copier-template ../my-skill
python3 -I _tools/verify_repo.py ../my-skill --check-out runs/my-skill/check.md
```

```bash
# Update an existing stamped repo, verify locally, and check live GitHub SEO
cd ../my-skill && uvx copier update
python3 -I ~/.agents/skills/repo-factory/_tools/verify_repo.py ../my-skill \
  --check-remote poferraz/my-skill
```

## Limitations

- **Social preview upload is manual:** GitHub APIs and `gh repo edit` cannot upload custom `1280x640` OpenGraph images programmatically; Stage 5 outputs `<target-repo>`'s `social-preview.svg` and prompts the user to upload a PNG/JPG under **Settings -> General -> Social preview**.
- **OIDC trusted publishing setup:** `enable_oidc_publish: true` scaffolds the workflow job, but npm/PyPI trust relationships must still be configured once in the registry UI.
- **`repolinter` requires Node/`npx`:** Offline environments fall back to `_tools/verify_repo.py` alone.

## Troubleshooting

| Symptom | Cause | Solution |
|---|---|---|
| `uvx copier` command not found | `uv` is missing or not on `PATH` | Install `uv` and verify `uvx copier --version` before Stage 2 |
| `verify_repo.py` writes `fail: unrendered Jinja syntax` | Leftover `{{` or `{%` in a stamped file | Fix the `.jinja` file (wrap GitHub Actions `${{ ... }}` in `{% raw %}...{% endraw %}`) and re-stamp |
| `verify_repo.py` fails contrast `< 4.5:1` | Custom SVG hex colors violate WCAG AA | Pick darker ink or lighter surface from `_shared/brand-presets.md` |
| `verify_repo.py --check-remote` fails on topics | Repo has `< 5` or `> 10` GitHub topics | Run `gh repo edit <owner>/<repo> --add-topic ...` with 5–10 kebab-case tags |
| `copier update` reports merge conflicts | Local edits overlap upstream template diffs | Resolve standard Git conflict markers or `.rej` files, then re-run `_tools/verify_repo.py` |
