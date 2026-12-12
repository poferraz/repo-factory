# Per-Run Artifacts (`runs/`)

Each repository stamped by `repo-factory` gets its own folder `runs/<repo-slug>/` holding:

- `repo-spec.yml` — Stage 01 specification (copied from `_templates/repo-spec.yml`, passed to `uvx copier copy --data-file`)
- `check.md` — Stage 05 deterministic verdict written by `_tools/verify_repo.py` (`pass` or `fail: <why>` on line 1)

This keeps reusable factory templates (`_shared/`) strictly separate from per-repo run state.
