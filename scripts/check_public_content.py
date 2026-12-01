#!/usr/bin/env python3
"""Public-content gate for the site sources and the built site.

Two kinds of rules:

* Generic leak patterns, defined here (private IPs, host:port, unlisted
  *.ox.ac.uk hosts, unlisted e-mail addresses, VPN markers, placeholder text).
* Specific sensitive terms (internal hostnames, confidential project names,
  people who have not consented). These are NEVER stored in this public repo:
  CI reads them from the CONTENT_DENYLIST secret (newline-separated) and the
  pre-commit hook from the gitignored file .denylist.local. Matches are
  reported as file:line only; the term itself is never printed.

Usage: check_public_content.py PATH [PATH ...]   (exit 1 on any finding)
"""
from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LOCAL_DENYLIST = ROOT / ".denylist.local"

TEXT_SUFFIXES = {
    ".md", ".html", ".htm", ".yml", ".yaml", ".css", ".js", ".json",
    ".txt", ".xml", ".svg", ".toml", ".py", ".csv",
}
# Material's own bundled assets in the built site (vendor code, not our content).
VENDOR_PARTS = ("assets/javascripts/", "assets/stylesheets/")

# Public hosts under ox.ac.uk that may appear on the site.
ALLOWED_OX_HOSTS = {
    "ox.ac.uk", "www.ox.ac.uk",
    "kennedy.ox.ac.uk", "www.kennedy.ox.ac.uk",
    "ndorms.ox.ac.uk", "www.ndorms.ox.ac.uk",
    "idrm.ox.ac.uk", "www.idrm.ox.ac.uk",
    "medsci.ox.ac.uk", "www.medsci.ox.ac.uk",
    "bmrc.ox.ac.uk", "www.bmrc.ox.ac.uk",
    "imm.ox.ac.uk", "www.imm.ox.ac.uk",
    "chg.ox.ac.uk", "www.chg.ox.ac.uk",
    "it.ox.ac.uk",                       # rfs-help@ role mailbox
}
# Addresses cleared for publication (role mailboxes / consenting people).
ALLOWED_EMAILS: set[str] = {
    "ka.ko@kennedy.ox.ac.uk",
    "marco.fritzsche@kennedy.ox.ac.uk",
    "rfs-help@it.ox.ac.uk",          # IT Services role mailbox
}

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("private-ip", re.compile(
        r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2}|127\.0\.0\.1)\b")),
    ("host-port", re.compile(r"\b(?:localhost|[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)*):\d{4,5}\b", re.I)),
    ("vpn", re.compile(r"\btailscale\b|\.ts\.net\b|\bwireguard\b", re.I)),
    ("placeholder", re.compile(r"lorem ipsum|\bTODO\b|\bFIXME\b|\bTBA\b|\bXXX\b", re.I)),
    # House style: brackets, commas and slashes only (no middle dot, em dash, en dash).
    ("punctuation", re.compile("[\u00b7\u2014\u2013]")),
    # House style: "lightsheet" is one word.
    ("spelling", re.compile(r"\blight[- ]sheet", re.I)),
]
OX_HOST = re.compile(r"\b((?:[a-z0-9-]+\.)+ox\.ac\.uk)\b", re.I)
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")


@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    rule: str
    detail: str = ""


def load_terms(local_file: Path | None = None) -> list[str]:
    """Sensitive terms from $CONTENT_DENYLIST and the gitignored local file."""
    raw = os.environ.get("CONTENT_DENYLIST", "").splitlines()
    local_file = Path(os.environ.get("DENYLIST_FILE", local_file or DEFAULT_LOCAL_DENYLIST))
    if local_file.is_file():
        raw += local_file.read_text(encoding="utf-8").splitlines()
    terms = {t.strip().lower() for t in raw if t.strip() and not t.strip().startswith("#")}
    return sorted(terms)


def _iter_files(paths):
    for p in map(Path, paths):
        if p.is_file():
            yield p
        elif p.is_dir():
            yield from (f for f in sorted(p.rglob("*")) if f.is_file())


def _is_text(path: Path) -> bool:
    if path.suffix.lower() not in TEXT_SUFFIXES and path.name != ".denylist.local":
        return False
    return not any(part in path.as_posix() for part in VENDOR_PARTS)


def scan(paths, terms: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for f in _iter_files(paths):
        if not _is_text(f):
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for rule, rx in RULES:
                m = rx.search(line)
                if m:
                    findings.append(Finding(f, n, rule, m.group(0)))
            for m in OX_HOST.finditer(line):
                if m.group(1).lower() not in ALLOWED_OX_HOSTS:
                    findings.append(Finding(f, n, "internal-host", m.group(1)))
            for m in EMAIL.finditer(line):
                if m.group(0).lower() not in ALLOWED_EMAILS:
                    findings.append(Finding(f, n, "email", m.group(0)))
            low = line.lower()
            if any(t in low for t in terms):
                findings.append(Finding(f, n, "denylisted-term"))  # never record the term
    return findings


def report(findings: list[Finding]) -> None:
    for f in findings:
        detail = f" ({f.detail})" if f.detail else ""
        print(f"{f.path}:{f.line}: {f.rule}{detail}", file=sys.stderr)
    if findings:
        print(f"\ncontent gate: {len(findings)} finding(s). Remove them, or extend the "
              "allowlists in scripts/check_public_content.py if the content is cleared.", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    findings = scan(argv, load_terms())
    report(findings)
    if not findings:
        print("content gate: OK")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
