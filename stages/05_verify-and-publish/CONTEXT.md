# 05_verify-and-publish - run outside judge and push on approval

One job: run the deterministic outside-judge verifier, write `check.md`, and publish to GitHub only after a `pass` verdict and explicit user approval.

## Inputs
- Working (this run): `../../runs/{slug}/repo-spec.yml`
- Reference (every run): `../../_shared/conventions.md`

Do NOT load: `../../_shared/copier-template/` or `../../_shared/brand-presets.md`.

## Process
1. From the skill root, run the deterministic outside-judge verifier and write `check.md`:
   `python3 -I _tools/verify_repo.py <target_dir> --check-out runs/{slug}/check.md`
2. Optionally run TODO Group repolinter if Node/npm is online:
   `npx --yes repolinter lint <target_dir>`
3. If `runs/{slug}/check.md` starts with `fail:`, stop immediately and fix the issue in `<target_dir>` (or upstream template) — never push a failing repo.
4. Once `check.md` reads `pass`, stage and commit inside `<target_dir>` using a Conventional Commit (`feat: initial standardized repository scaffold`), then **stop at the Pre-Push Gate** showing `git ls-files`, `check.md`, and the exact `gh repo create` + `gh repo edit` commands.
5. Only after explicit user approval: run `gh repo create` with `--push`, apply topics via `gh repo edit --add-topic`, verify live remote metadata with `python3 -I _tools/verify_repo.py <target_dir> --check-remote <owner>/<repo>`, and remind the user of the optional manual 1280x640 Social Preview upload.

## Outputs
- `check.md` (`pass` or `fail: <why>`) -> `../../runs/{slug}/check.md`
- Published GitHub repository (only after approval)

## Check
`runs/{slug}/check.md` starts with `pass`, `git status` is clean, user approves push, and `--check-remote <owner>/<repo>` passes after push.
