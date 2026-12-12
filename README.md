<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.png">
    <img alt="Repo Factory — 5-Stage ICM Pipeline for Standardized GitHub Repositories" src="assets/banner-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/poferraz/repo-factory/actions/workflows/ci.yml"><img src="https://github.com/poferraz/repo-factory/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://securityscorecards.dev/viewer/?uri=github.com/poferraz/repo-factory"><img src="https://api.securityscorecards.dev/projects/github.com/poferraz/repo-factory/badge" alt="OpenSSF Scorecard"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-121212.svg" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/SkillEvaluator-100%2F100%20(A)-C81E1E.svg" alt="SkillEvaluator 100/100 Grade A">
  <img src="https://img.shields.io/badge/ICM_Pipeline-5_Stages-525252.svg" alt="5-Stage ICM Pipeline">
</p>

**Repo Factory** is an agent skill that scaffolds, brands, release-wires, and verifies new GitHub repositories the exact same way every time — with zero structure drift.

Built as a **5-stage Interpretable Context Methodology (ICM) Pipeline** wrapping **Copier 9**, **Google `release-please`**, **OpenSSF Scorecard**, **GitHub SEO**, **WCAG AA light/dark branding**, and a zero-dependency **outside-judge verifier** (`_tools/verify_repo.py`).

---

## Why Repo Factory?

When AI coding agents create GitHub repositories from scratch, every repo turns out slightly different: missing `SECURITY.md` or YAML issue forms, hand-rolled release tags, unpinned CI workflows, zero GitHub topics, or bloated prompts that dump 30 template files into context.

Repo Factory separates **structural scaffolding** from **application code**:

- **Same structure every time:** One live Copier 9 template (`_shared/copier-template/`) stamps canonical health files, Dependabot, YAML issue forms, PR templates, `release-please`, and OpenSSF Scorecard in one deterministic pass.
- **Updateable after creation:** Every stamped repo keeps `.copier-answers.yml`, so upstream template improvements merge cleanly via `uvx copier update`.
- **Low-context ICM architecture:** The agent loads only the active stage (`2,279`–`3,267` tokens per stage) and never reads raw Jinja templates into chat context.
- **Deterministic verification:** `_tools/verify_repo.py` checks required files, unrendered Jinja syntax, `release-please` JSON/SemVer validity, WCAG AA contrast (`>= 4.5:1`), repo hygiene, and live GitHub SEO topics before anything is pushed.

---

## Install

### One-command install (recommended)

```bash
npx skills add poferraz/repo-factory
```

### Manual install

```bash
# Antigravity, Codex, and Gemini CLI
git clone https://github.com/poferraz/repo-factory.git ~/.agents/skills/repo-factory

# Claude Code
git clone https://github.com/poferraz/repo-factory.git ~/.claude/skills/repo-factory
```

### Prerequisites

| Tool | Purpose | Check |
|---|---|---|
| **Python 3.11+** | Runs `_tools/links.py` and `_tools/verify_repo.py` (stdlib only) | `python3 --version` |
| **Git + `gh` CLI** | Repository creation, branch push, and GitHub SEO topics | `gh auth status` |
| **`uv` / `uvx`** | Executes Copier 9 with zero global installs | `uvx copier --version` |
| **Node / `npx`** *(optional)* | Runs `repolinter` community-health checks | `npx --version` |

---

## The 5-Stage ICM Pipeline

Every stage reads only its own contract and stops at an explicit check gate — human confirmation or a deterministic `check.md` verdict (`pass` / `fail: <why>`).

| Stage | Contract | What It Produces | Check Gate | Context Budget |
|---|---|---|---|---|
| **1. Frame** | [`stages/01_frame/CONTEXT.md`](stages/01_frame/CONTEXT.md) | `runs/<slug>/repo-spec.yml` (flavor, license, preset, SEO) | Human approves spec | ~2.3K tokens |
| **2. Scaffold** | [`stages/02_scaffold/CONTEXT.md`](stages/02_scaffold/CONTEXT.md) | Stamped repo + `.copier-answers.yml` via `uvx copier` | Human inspects tree | ~2.5K tokens |
| **3. Brand** | [`stages/03_brand/CONTEXT.md`](stages/03_brand/CONTEXT.md) | Adaptive light/dark hero SVGs + `1280×640` Social Preview | WCAG AA (`>= 4.5:1`) + review | ~2.7K tokens |
| **4. Release & SEO** | [`stages/04_release-and-seo/CONTEXT.md`](stages/04_release-and-seo/CONTEXT.md) | `release-please`, package tags, OIDC/GHCR, `gh` SEO commands | Human approves release wiring | ~3.0K tokens |
| **5. Verify & Publish** | [`stages/05_verify-and-publish/CONTEXT.md`](stages/05_verify-and-publish/CONTEXT.md) | `runs/<slug>/check.md` -> `gh repo create` + topics + remote check | Outside-judge `pass` + Pre-Push Gate | ~3.3K tokens |

---

## Supported Repository Flavors

Pick one `flavor` in Stage 1. Copier emits only the files, package metadata, and CI gates that belong to that stack:

| Flavor | `release-please` Type | Emitted Flavor Files | Package & Discovery Tags | Default CI (`ci.yml`) |
|---|---|---|---|---|
| `agent-skill` | `simple` | `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | YAML frontmatter (`name`, `description`, `license`) + `npx skills add` | Validates `SKILL.md` frontmatter & hygiene |
| `polyglot` | `simple` | Universal health files, `docs/`, `.github/` | GitHub topics + SemVer release tags + optional GHCR | Checks required files, JSON validity, hygiene |
| `typescript` | `node` | `package.json`, `src/index.ts` | `package.json` `keywords`, `repository`, optional npm OIDC publish | `npm install` + TypeScript/build/test gate |
| `python` | `python` | `pyproject.toml`, `src/<pkg>/__init__.py` | `pyproject.toml` `keywords`, `classifiers`, optional PyPI OIDC publish | `uv` / `python3` package check gate |

---

## Built-In Brand Presets (WCAG AA Verified)

Every stamped repo includes adaptive `<picture>` light/dark README banners (`1200×360`) and a `1280×640` Social Preview SVG using system font stacks (zero external `@import` fonts) and verified `>= 4.5:1` foreground contrast:

| Preset | Aesthetic | Light Accent | Dark Accent |
|---|---|---|---|
| `swiss-proof` *(default)* | Swiss Red-Pen Proof Sheet — blunt editorial framing | `#C81E1E` on `#FAFAFA` | `#F87171` on `#101216` |
| `avionics` | Flight-Test Instrumentation — hairline grid, calibration amber | `#B45309` on `#F4F6F8` | `#F59E0B` on `#0E141B` |
| `archival-etching` | Archival Etching & Spec Sheet — warm plate ink, vermilion stamp | `#B83B2A` on `#F7F4EC` | `#E86A58` on `#111317` |

---

## Usage Examples

### Prompting your agent

- *"Create a standardized GitHub repo for my new agent skill `prompt-audit` with Swiss proof-sheet branding and MIT license."*
- *"Scaffold a public Python CLI repo `trace-diff` using `repo-factory` with PyPI OIDC trusted publishing and release-please tags."*
- *"Set up a standardized TypeScript repo with `avionics` branding, npm keywords, OpenSSF Scorecard, and 8 GitHub SEO topics."*
- *"Update `my-skill` to the latest `repo-factory` template and verify all checks still pass before I commit."*

### Direct CLI usage

```bash
# Stamp a repository from a Stage 1 spec and verify with the outside judge
uvx copier copy --defaults --data-file runs/my-skill/repo-spec.yml \
  _shared/copier-template ../my-skill

python3 -I _tools/verify_repo.py ../my-skill --check-out runs/my-skill/check.md
```

```bash
# Upgrade an existing stamped repo and verify both local files and live GitHub SEO
cd ../my-skill && uvx copier update
python3 -I ~/.agents/skills/repo-factory/_tools/verify_repo.py ../my-skill \
  --check-remote poferraz/my-skill
```

---

## Repository Map

```text
repo-factory/
├── SKILL.md                    # Agent Skills standard entrypoint (L0)
├── CONTEXT.md                  # ICM workspace router (L1)
├── AGENTS.md                   # Maintenance contract for workspace edits
├── CLAUDE.md / GEMINI.md       # Thin host adapters -> AGENTS.md
├── stages/                     # 5 isolated ICM stage contracts (L2)
│   ├── 01_frame/CONTEXT.md
│   ├── 02_scaffold/CONTEXT.md
│   ├── 03_brand/CONTEXT.md
│   ├── 04_release-and-seo/CONTEXT.md
│   └── 05_verify-and-publish/CONTEXT.md
├── _shared/                    # Reference specs & live Copier 9 template (L3)
│   ├── conventions.md
│   ├── flavors.md
│   ├── brand-presets.md
│   └── copier-template/
├── _templates/                 # Stage 1 repo-spec.yml & stage contract template
├── _tools/
│   ├── links.py                # ICM internal link & input-reference checker
│   └── verify_repo.py          # Stdlib outside-judge verifier (writes check.md)
├── assets/                     # Nano Banana 3 light/dark banners, logo, social preview
└── runs/                       # Local per-repo run outputs (gitignored except README)
```

---

## Credits & References

- **Interpretable Context Methodology (ICM):** Folder-as-agent-architecture layered routing (`arXiv:2603.16021`).
- **Tooling:** [Copier](https://copier.readthedocs.io/), [Google `release-please`](https://github.com/googleapis/release-please), [OpenSSF Scorecard](https://scorecard.dev/), and [Repolinter](https://github.com/todogroup/repolinter).
- **Branding:** Custom light/dark hero banners, transparent RGBA emblem (`assets/logo.png`), and `1280×640` OpenGraph social card (`assets/social-preview.png`) crafted with **Gemini Nano Banana 3**.

---

<p align="center">
  <img src="assets/logo.png" alt="Repo Factory Emblem" width="72"><br>
  <sub>MIT License · Copyright © 2026 Paulo Ferraz</sub>
</p>
