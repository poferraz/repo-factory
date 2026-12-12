# Repo Factory

An ICM Pipeline skill that stamps, brands, configures, and verifies standardized GitHub repositories via `uvx copier` and `_tools/verify_repo.py`.

## Where Things Live

| Path | Role |
|---|---|
| `SKILL.md` | Agent skill entrypoint and progressive-disclosure rules |
| `CONTEXT.md` | Five-stage pipeline map and handoff table |
| `stages/` | Numbered L2 stage contracts (`01_frame` through `05_verify-and-publish`) |
| `_shared/` | L3 factory: conventions, flavor rules, brand presets, and `copier-template/` |
| `_templates/` | Blank `repo-spec.yml` and stage contract template |
| `_tools/` | `links.py` (workspace checker) and `verify_repo.py` (stamped repo outside judge) |
| `runs/` | L4 per-repo product state (`repo-spec.yml`, `check.md`) |

## Route by Task

| If | Go to | Then |
|---|---|---|
| creating a new standardized repo | [CONTEXT.md](CONTEXT.md) | follow stages `01` -> `05`, stopping at each check |
| starting stage 01 directly | [01_frame](stages/01_frame/CONTEXT.md) | save `runs/<slug>/repo-spec.yml` and stop for review |
| checking run status | [runs/README.md](runs/README.md) | inspect `runs/<slug>/` for `repo-spec.yml` and `check.md` |
| verifying workspace links | `_tools/links.py` | run `python3 -I _tools/links.py` |
| verifying a stamped target repo | `_tools/verify_repo.py` | run `python3 -I _tools/verify_repo.py <target_dir>` |

## Invariant Notes

- Never load `_shared/copier-template/` files during a repo-creation run; invoke `uvx copier`.
- Never push or create a remote repo until `check.md` reads `pass` and the user approves Stage 5.
