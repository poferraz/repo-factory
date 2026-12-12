# Brand Presets (WCAG AA Verified)

Every repo includes `assets/banner-light.svg` (`1200x360`), `assets/banner-dark.svg` (`1200x360`), and `assets/social-preview.svg` (`1280x640`). Choose one `brand_preset` in Stage 1 or customize in Stage 3.

| Preset (`brand_preset`) | Aesthetic | Light Theme (`#FFFFFF` GitHub) | Dark Theme (`#0D1117` GitHub) |
|---|---|---|---|
| `swiss-proof` *(default)* | Swiss Red-Pen Proof Sheet — blunt editorial framing, red proof accents | Surface `#FAFAFA` · Border `#D4D4D8` · Ink `#121212` · Muted `#525252` · Accent `#C81E1E` | Surface `#101216` · Border `#2D333B` · Ink `#F3F4F6` · Muted `#9CA3AF` · Accent `#F87171` |
| `avionics` | Flight-Test Instrumentation — hairline grid, calibration amber | Surface `#F4F6F8` · Border `#CBD5E1` · Ink `#111820` · Muted `#4A5563` · Accent `#B45309` | Surface `#0E141B` · Border `#253241` · Ink `#EDF2F7` · Muted `#94A3B8` · Accent `#F59E0B` |
| `archival-etching` | Archival Etching & Spec Sheet — warm plate ink, vermilion stamp | Surface `#F7F4EC` · Border `#D6CFC2` · Ink `#171614` · Muted `#5A554C` · Accent `#B83B2A` | Surface `#111317` · Border `#2A2E37` · Ink `#EFECE4` · Muted `#A39E93` · Accent `#E86A58` |

## Customizing in Stage 3
- Every foreground-on-surface contrast ratio is checked automatically by `_tools/verify_repo.py` (`>= 4.5:1` WCAG AA).
- When editing SVG copy (for example adding 2–4 project highlights or customizing the subtitle), keep system font stacks only (zero external `@import` fonts) so GitHub's SVG sanitizer renders text cleanly.
- If the user wants a raster PNG social preview (`1280x640`), export from `assets/social-preview.svg` locally or design one separately, keeping it under `1 MB`.
