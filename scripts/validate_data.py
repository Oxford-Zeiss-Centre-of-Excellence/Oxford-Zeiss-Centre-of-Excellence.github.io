#!/usr/bin/env python3
"""Validate every data/*.yml against schemas/models.py (exit 1 on errors)."""
from __future__ import annotations

import sys
from pathlib import Path

import yaml
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schemas.models import SCHEMAS  # noqa: E402


def validate_dir(data_dir: Path, docs_dir: Path | None = None) -> list[str]:
    docs_dir = Path(docs_dir) if docs_dir else ROOT / "docs"
    errors: list[str] = []
    for f in sorted(Path(data_dir).glob("*.y*ml")):
        model = SCHEMAS.get(f.name)
        if model is None:
            errors.append(f"{f.name}: no schema registered (add it to schemas/models.py)")
            continue
        items = yaml.safe_load(f.read_text(encoding="utf-8")) or []
        if not isinstance(items, list):
            errors.append(f"{f.name}: top level must be a list")
            continue
        seen: set[str] = set()
        for i, item in enumerate(items):
            try:
                obj = model.model_validate(item)
            except ValidationError as e:
                for err in e.errors():
                    loc = ".".join(str(x) for x in err["loc"]) or "(entry)"
                    errors.append(f"{f.name}[{i}] {loc}: {err['msg']}")
                continue
            image = getattr(obj, "image", None)
            if image and not (docs_dir / image).is_file():
                errors.append(f"{f.name}[{i}] image: {image} not found under docs/")
            name = getattr(obj, "name", None)
            if name in seen:
                errors.append(f"{f.name}[{i}]: duplicate name {name!r}")
            seen.add(name)
    return errors


def main() -> int:
    errors = validate_dir(ROOT / "data")
    for e in errors:
        print(e, file=sys.stderr)
    print("data: OK" if not errors else f"data: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
