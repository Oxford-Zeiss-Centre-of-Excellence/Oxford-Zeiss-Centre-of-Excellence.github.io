"""mkdocs-macros: render data/*.yml into native Material grid cards.

Only entries with `public: true` are rendered. `public: false` means
"cleared but not featured yet" -- it is NOT a confidentiality control:
anything in this repo is public. Unapproved material lives in private repos.
"""
from __future__ import annotations

from pathlib import Path

import yaml

DATA = Path(__file__).parent / "data"

STATUS_LABEL = {"released": "Released", "beta": "Beta", "in-development": "In development"}
MODALITY_LABEL = {
    "general": "General", "lightsheet": "Lightsheet", "llsm": "Lattice lightsheet",
    "confocal": "Confocal", "histology": "Histology / WSI", "flim": "FLIM",
    "sim": "SIM / super-resolution", "lightfield": "Light field", "tracking": "Tracking", "hpc": "HPC", "data": "Data / formats",
}
CATEGORY_ICON = {
    "tool": ":material-application-cog:", "library": ":material-package-variant:",
    "template": ":material-file-document-outline:", "infrastructure": ":material-server-network:",
    "legacy": ":material-archive-outline:",
}


def _load(name: str) -> list[dict]:
    items = yaml.safe_load((DATA / name).read_text(encoding="utf-8")) or []
    return [i for i in items if i.get("public")]


def _org(item: dict) -> str:
    if item.get("org"):
        return item["org"]
    repo = item.get("repo") or ""
    return "bpi" if "github.com/bpi-oxford/" in repo else "personal" if "github.com/jackyko1991/" in repo else "ozcoe"


def _badges(item: dict) -> str:
    mods = " ".join(f'<span class="bia-tag">{MODALITY_LABEL[m]}</span>' for m in item["modality"])
    status = item["status"]
    return f'<span class="bia-status bia-status--{status}">{STATUS_LABEL[status]}</span> {mods}'


def _rel(env, path: str) -> str:
    """Path under docs/ made relative to the page being rendered."""
    depth = env.page.file.src_uri.count("/") if getattr(env, "page", None) else 0
    return "../" * depth + path


def define_env(env):
    @env.macro
    def software_cards(category: str | None = None, status: str | None = None,
                       exclude_status: str | None = None, org: str | None = None) -> str:
        items = _load("software.yml")
        if org:
            items = [i for i in items if _org(i) == org]
        if category:
            items = [i for i in items if i["category"] == category]
        if status:
            items = [i for i in items if i["status"] == status]
        if exclude_status:
            items = [i for i in items if i["status"] != exclude_status]
        if not items:
            return "_Nothing listed yet._"
        cards = []
        for i in items:
            links = []
            if i.get("docs"):
                links.append(f"[:material-book-open-variant: Docs]({i['docs']})")
            if i.get("repo"):
                links.append(f"[:fontawesome-brands-github: Code]({i['repo']})")
            if i.get("licence"):
                links.append(f"<span class='bia-licence'>{i['licence']}</span>")
            img = (f"-   ![{i['name']}]({_rel(env, i['image'])}){{ .bia-card-img loading=lazy }}\n\n    "
                   if i.get("image") else "-   ")
            cards.append(
                f"{img}{CATEGORY_ICON[i['category']]} **{i['name']}**\n\n"
                f"    ---\n\n"
                f"    {i['summary']}\n\n"
                f"    {_badges(i)}\n\n"
                + (f"    {' / '.join(links)}\n" if links else "")
            )
        return '<div class="grid cards" markdown>\n\n' + "\n".join(cards) + "\n</div>\n"

    @env.macro
    def people_cards(team: str | None = None) -> str:
        items = _load("people.yml")
        if team:
            items = [i for i in items if i["team"] == team]
        if not items:
            return "_Coming soon._"
        cards = []
        for p in items:
            name = f"[{p['name']}]({p['profile']})" if p.get("profile") else p["name"]
            focus = f"\n\n    {p['focus']}" if p.get("focus") else ""
            email = f"\n\n    :material-email-outline: [{p['email']}](mailto:{p['email']})" if p.get("email") else ""
            cards.append(f"-   :material-account-circle: **{name}**\n\n    ---\n\n    {p['role']}{focus}{email}\n")
        return '<div class="grid cards" markdown>\n\n' + "\n".join(cards) + "\n</div>\n"
