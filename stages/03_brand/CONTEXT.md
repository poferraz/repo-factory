# 03_brand - finalize light/dark SVGs and social card

One job: ensure the stamped repository's hero banners and social preview card match the user's chosen brand preset and pass WCAG AA contrast.

## Inputs
- Working (this run): `../../runs/{slug}/repo-spec.yml`
- Reference (every run): `../../_shared/brand-presets.md`

Do NOT load: `../../_shared/flavors.md` or `../../_shared/copier-template/`.

## Process
1. Confirm the active `brand_preset` (`swiss-proof`, `avionics`, or `archival-etching`) or apply any custom copy/tagline tweaks requested for `<target_dir>/assets/banner-light.svg`, `banner-dark.svg`, and `social-preview.svg`.
2. Confirm `<target_dir>/README.md` opens with the `<picture>` tag referencing `assets/banner-dark.svg` (`prefers-color-scheme: dark`) and `assets/banner-light.svg`.
3. Run the deterministic contrast check from the skill root:
   `python3 -I _tools/verify_repo.py <target_dir>`
4. If a browser with remote debugging is available, optionally render the SVGs on `#ffffff` and `#0d1117` to inspect for clipping.

## Outputs
- Verified `banner-light.svg`, `banner-dark.svg`, `social-preview.svg` -> `<target_dir>/assets/`

## Check
All SVG contrast checks pass `>= 4.5:1` and the user approves the chosen brand look and wording.
