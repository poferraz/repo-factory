# Pipeline — Five Stages from Idea to Verified GitHub Repo

Each stage reads its own `CONTEXT.md`, runs only its named inputs/tools, writes its output, and **stops at its check**. Nothing advances on a failed check.

| Stage | One Job | Primary Output / State | Check Gate |
|---|---|---|---|
| [01_frame](stages/01_frame/CONTEXT.md) | Collect repo metadata, flavor, SEO, and package choices | `runs/<slug>/repo-spec.yml` | Human confirms spec |
| [02_scaffold](stages/02_scaffold/CONTEXT.md) | Stamp repo tree via `uvx copier copy` and `git init -b main` | `<target_dir>/` + `.copier-answers.yml` | Human inspects generated tree |
| [03_brand](stages/03_brand/CONTEXT.md) | Apply/customize light & dark SVG banners + social preview | `assets/*.svg` + `<picture>` in `README.md` | Contrast check + human visual review |
| [04_release-and-seo](stages/04_release-and-seo/CONTEXT.md) | Lock `release-please`, package tags, CI/Scorecard, and `gh` SEO | Release manifests + prepared `gh` commands | Human confirms tags, SEO, and workflows |
| [05_verify-and-publish](stages/05_verify-and-publish/CONTEXT.md) | Run deterministic outside judge (`verify_repo.py`), then publish on approval | `runs/<slug>/check.md` (`pass`) + live repo | Deterministic `pass` + explicit user go-ahead |

Target context load per stage: `< 4,000` tokens (hard ICM ceiling `< 8,000`). Do not load `_shared/copier-template/` into chat.
