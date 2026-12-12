#!/usr/bin/env python3
"""Deterministic outside-judge verifier for repositories stamped by repo-factory.

Standard library only (Python 3.11+). Writes check.md when --check-out is passed,
starting line 1 with `pass` or `fail: <summary>` per ICM Invariant 6.

Usage:
    python3 -I _tools/verify_repo.py <target_dir> [--flavor auto|agent-skill|polyglot|typescript|python]
                                                  [--check-out path/to/check.md]
                                                  [--check-remote owner/repo]
"""
import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

REQUIRED_SHARED_FILES = [
    "README.md",
    "LICENSE",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".gitignore",
    ".editorconfig",
    ".repolinterrc.json",
    ".copier-answers.yml",
    "release-please-config.json",
    ".release-please-manifest.json",
    "docs/README.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/dependabot.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/workflows/ci.yml",
    ".github/workflows/release-please.yml",
    ".github/workflows/scorecard.yml",
    "assets/banner-light.svg",
    "assets/banner-dark.svg",
    "assets/social-preview.svg",
]

PRESETS = {
    "swiss-proof": {
        "light": ("#FAFAFA", ("#121212", "#525252", "#C81E1E")),
        "dark": ("#101216", ("#F3F4F6", "#9CA3AF", "#F87171")),
    },
    "avionics": {
        "light": ("#F4F6F8", ("#111820", "#4A5563", "#B45309")),
        "dark": ("#0E141B", ("#EDF2F7", "#94A3B8", "#F59E0B")),
    },
    "archival-etching": {
        "light": ("#F7F4EC", ("#171614", "#5A554C", "#B83B2A")),
        "dark": ("#111317", ("#EFECE4", "#A39E93", "#E86A58")),
    },
}

SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}
JINJA_TOKENS = ("{{", "}}", "{%", "%}")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")


def find_hygiene_issue(text: str) -> str | None:
    if "/Users/" in text:
        return "local macOS path"
    if re.search(r"/home/[a-zA-Z0-9_.-]+/", text):
        return "local Linux path"
    if re.search(r"file:///[^\s)`\"'<>]+", text):
        return "local file URI link"
    if "PRIVATE KEY-----" in text:
        return "private key block"
    return None


def parse_flat_yaml(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    if not path.is_file():
        return data
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        k, v = s.split(":", 1)
        data[k.strip()] = v.strip().strip("\"'")
    return data


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip("\"'")
    return data


def rel_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(bg: str, fg: str) -> float:
    l1, l2 = rel_luminance(bg), rel_luminance(fg)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def check_target(target: Path, flavor_arg: str, check_remote: str | None) -> tuple[list[str], list[str]]:
    failures: list[str] = []
    notes: list[str] = []

    if not target.is_dir():
        return [f"target directory does not exist: {target}"], notes

    answers = parse_flat_yaml(target / ".copier-answers.yml")
    flavor = answers.get("flavor", "") if flavor_arg == "auto" else flavor_arg
    if flavor not in {"agent-skill", "polyglot", "typescript", "python"}:
        failures.append(f"could not resolve valid flavor (got {flavor!r})")
    preset = answers.get("brand_preset", "swiss-proof")
    if preset not in PRESETS:
        preset = "swiss-proof"
    notes.append(f"flavor={flavor} brand_preset={preset}")

    # 1. Canonical shared files
    for rel in REQUIRED_SHARED_FILES:
        if not (target / rel).is_file():
            failures.append(f"missing required file: {rel}")

    # 2. Flavor-specific files & package tags
    if flavor == "agent-skill":
        for rel in ("SKILL.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            if not (target / rel).is_file():
                failures.append(f"missing agent-skill file: {rel}")
        if (target / "SKILL.md").is_file():
            fm = parse_frontmatter(target / "SKILL.md")
            for key in ("name", "description", "license"):
                if not fm.get(key):
                    failures.append(f"SKILL.md frontmatter missing '{key}'")
    elif flavor == "typescript":
        for rel in ("package.json", "src/index.ts"):
            if not (target / rel).is_file():
                failures.append(f"missing typescript file: {rel}")
        if (target / "package.json").is_file():
            try:
                pkg = json.loads((target / "package.json").read_text(encoding="utf-8"))
                for key in ("name", "version", "description", "license", "repository"):
                    if not pkg.get(key):
                        failures.append(f"package.json missing '{key}'")
                if len(pkg.get("keywords", [])) < 3:
                    failures.append("package.json keywords must have >= 3 entries")
            except json.JSONDecodeError as exc:
                failures.append(f"invalid package.json: {exc}")
    elif flavor == "python":
        py_path = target / "pyproject.toml"
        if not py_path.is_file():
            failures.append("missing python file: pyproject.toml")
        else:
            try:
                py_data = tomllib.loads(py_path.read_text(encoding="utf-8"))
                proj = py_data.get("project", {})
                for key in ("name", "version", "description", "urls"):
                    if not proj.get(key):
                        failures.append(f"pyproject.toml [project] missing '{key}'")
                if len(proj.get("keywords", [])) < 3:
                    failures.append("pyproject.toml [project].keywords must have >= 3 entries")
            except tomllib.TOMLDecodeError as exc:
                failures.append(f"invalid pyproject.toml: {exc}")
        init_hits = list((target / "src").glob("*/__init__.py")) if (target / "src").is_dir() else []
        if not init_hits:
            failures.append("missing python package src/<pkg>/__init__.py")

    # 3. JSON & SemVer manifest validation
    for cfg in ("release-please-config.json", ".release-please-manifest.json", ".repolinterrc.json"):
        p = target / cfg
        if p.is_file():
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                if cfg == ".release-please-manifest.json":
                    ver = data.get(".", "")
                    if not SEMVER_RE.match(str(ver)):
                        failures.append(f".release-please-manifest.json version invalid SemVer: {ver!r}")
            except json.JSONDecodeError as exc:
                failures.append(f"invalid JSON in {cfg}: {exc}")

    # 4. README <picture> light/dark check
    readme = target / "README.md"
    if readme.is_file():
        rtext = readme.read_text(encoding="utf-8", errors="replace")
        for needle in ("<picture>", "prefers-color-scheme: dark", "assets/banner-dark.svg", "assets/banner-light.svg"):
            if needle not in rtext:
                failures.append(f"README.md missing '{needle}'")

    # 5. SVG palette presence & WCAG AA contrast
    palette = PRESETS[preset]
    svg_checks = [
        ("assets/banner-light.svg", palette["light"][0], palette["light"][1]),
        ("assets/social-preview.svg", palette["light"][0], palette["light"][1]),
        ("assets/banner-dark.svg", palette["dark"][0], palette["dark"][1]),
    ]
    for rel, bg, fgs in svg_checks:
        p = target / rel
        if not p.is_file():
            continue
        stext = p.read_text(encoding="utf-8", errors="replace").lower()
        if bg.lower() not in stext:
            failures.append(f"{rel} missing surface color {bg}")
        for fg in fgs:
            if fg.lower() not in stext:
                failures.append(f"{rel} missing foreground color {fg}")
            ratio = contrast_ratio(bg, fg)
            notes.append(f"contrast {rel} {fg}/{bg}={ratio:.2f}:1")
            if ratio < 4.5:
                failures.append(f"{rel}: {fg} on {bg} contrast {ratio:.2f}:1 (< 4.5:1)")

    # 6. Unrendered Jinja & hygiene scan
    scanned = 0
    for f in sorted(target.rglob("*")):
        if not f.is_file():
            continue
        if SKIP_DIRS & set(f.relative_to(target).parts):
            continue
        rel = f.relative_to(target).as_posix()
        if f.name == ".env" or (f.name.startswith(".env.") and f.name != ".env.example"):
            failures.append(f"forbidden env file present: {rel}")
            continue
        if f.suffix.lower() not in {".md", ".txt", ".py", ".ts", ".js", ".json", ".toml", ".yml", ".yaml", ".svg"}:
            continue
        scanned += 1
        text = f.read_text(encoding="utf-8", errors="replace")
        jinja_scan_text = re.sub(r"\$\{\{.*?\}\}", "", text) if rel.startswith(".github/workflows/") else text
        if any(tok in jinja_scan_text for tok in JINJA_TOKENS):
            failures.append(f"unrendered Jinja syntax left in {rel}")
        issue = find_hygiene_issue(text)
        if issue:
            failures.append(f"hygiene ({issue}) matched in {rel}")
    notes.append(f"scanned={scanned} files")

    # 7. Optional remote GitHub SEO verification
    if check_remote:
        res = subprocess.run(
            ["gh", "repo", "view", check_remote, "--json", "description,repositoryTopics,isPrivate"],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            failures.append(f"gh repo view {check_remote} failed: {res.stderr.strip()}")
        else:
            meta = json.loads(res.stdout)
            desc = (meta.get("description") or "").strip()
            topics = meta.get("repositoryTopics") or []
            if not desc:
                failures.append(f"remote repo {check_remote} has empty description")
            elif len(desc) > 160:
                failures.append(f"remote repo {check_remote} description exceeds 160 chars ({len(desc)})")
            if not (5 <= len(topics) <= 10):
                failures.append(f"remote repo {check_remote} should have 5..10 topics, got {len(topics)}")
            notes.append(f"remote={check_remote} desc_len={len(desc)} topics={len(topics)}")

    return failures, notes


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify a repository stamped by repo-factory.")
    parser.add_argument("target_dir", help="Path to the stamped repository")
    parser.add_argument("--flavor", default="auto", choices=["auto", "agent-skill", "polyglot", "typescript", "python"])
    parser.add_argument("--check-out", help="Optional path to write check.md (pass / fail: ...)")
    parser.add_argument("--check-remote", help="Optional owner/repo to verify live GitHub SEO via gh CLI")
    args = parser.parse_args()

    target = Path(args.target_dir).resolve()
    failures, notes = check_target(target, args.flavor, args.check_remote)

    if args.check_out:
        out_path = Path(args.check_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        verdict = "pass" if not failures else f"fail: {failures[0]}"
        lines = [verdict, "", "## Details", *[f"- {n}" for n in notes]]
        if failures:
            lines += ["", "## Failures", *[f"- {f}" for f in failures]]
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    for n in notes:
        print(f"[info] {n}")
    if failures:
        print(f"\nFAIL ({len(failures)} issue(s)):")
        for item in failures:
            print(f" - {item}")
        sys.exit(1)

    print("\npass: repository verified")


if __name__ == "__main__":
    main()
