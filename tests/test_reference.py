"""Checks that the reference architecture's documents agree with each other."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = sorted((ROOT / "catalog").rglob("*.yaml"))
ADRS = {p.name[:3]: p for p in (ROOT / "docs" / "adr").glob("[0-9][0-9][0-9]-*.md")}


def _docs(path: Path) -> list[dict]:
    return [d for d in yaml.safe_load_all(path.read_text(encoding="utf-8-sig")) if d]


@pytest.mark.parametrize("path", CATALOG, ids=lambda p: p.name)
def test_catalog_entries_are_valid_backstage_entities(path: Path) -> None:
    for doc in _docs(path):
        assert doc["apiVersion"].startswith("backstage.io/")
        assert doc["kind"] and doc["metadata"]["name"]


def test_adr_references_resolve() -> None:
    """Every ADR-00N cited anywhere in the docs must exist."""
    cited = set()
    for md in ROOT.rglob("*.md"):
        cited |= set(re.findall(r"ADR-(\d{3})", md.read_text(encoding="utf-8-sig")))
    missing = sorted(n for n in cited if n not in ADRS)
    assert not missing, missing


def test_adr_index_lists_every_adr() -> None:
    index = (ROOT / "docs" / "adr" / "README.md").read_text(encoding="utf-8-sig")
    for number, path in ADRS.items():
        if number == "000":
            continue
        assert path.name in index or f"ADR-{number}" in index or number in index, path.name


def test_component_names_are_unique() -> None:
    names = [d["metadata"]["name"] for p in CATALOG for d in _docs(p) if d.get("kind") == "Component"]
    assert len(names) == len(set(names))
