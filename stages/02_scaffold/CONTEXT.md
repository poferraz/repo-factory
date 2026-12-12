# 02_scaffold - stamp repo via Copier and init git

One job: stamp the deterministic repository tree into `target_dir` using `uvx copier copy` and initialize a clean `main` Git branch.

## Inputs
- Working (this run): `../../runs/{slug}/repo-spec.yml`
- Reference (every run): `../../_shared/flavors.md`

Do NOT load: `../../_shared/copier-template/` files into context; let Copier read the directory directly.

## Process
1. If `runs/{slug}/repo-spec.yml` is missing or `target_dir` already contains an initialized git repo without user confirmation, stop and ask.
2. From the skill root, stamp the template deterministically:
   `uvx copier copy --defaults --data-file runs/{slug}/repo-spec.yml _shared/copier-template <target_dir>`
3. Initialize Git inside `<target_dir>`:
   `git -C <target_dir> init -b main`
4. Inspect `<target_dir>/.copier-answers.yml` and list the generated tree without reading every file into context.

## Outputs
- Stamped repository files and `.copier-answers.yml` -> `<target_dir>/`

## Check
Show the user the generated file tree and `.copier-answers.yml` and wait for confirmation before branding or publishing steps.
