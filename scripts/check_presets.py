#!/usr/bin/env python3
"""Offline, zero-dependency syntax and duplicate-style checks. No device access."""
from collections import Counter
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    ("presets/latin.xml", "fontFamilyUpdateRequest"),
    ("presets/zh-Hant.xml", "fallbackFontUpdateRequest"),
)

def check(path: Path, expected_root: str) -> tuple[int, int]:
    root = ET.parse(path).getroot()
    if root.tag != expected_root:
        raise ValueError(f"{path}: expected root {expected_root}, got {root.tag}")
    families = root.findall("family")
    if not families:
        raise ValueError(f"{path}: no font family")
    count = 0
    for family in families:
        label = family.get("name") or family.get("lang") or "<unnamed>"
        fonts = family.findall("font")
        if not fonts:
            raise ValueError(f"{path}: empty family {label}")
        pairs = [(font.get("weight"), font.get("slant")) for font in fonts]
        missing = [i for i, (weight, slant) in enumerate(pairs, 1) if weight is None or slant is None]
        if missing:
            raise ValueError(f"{path}: missing weight/slant in {label}: {missing}")
        repeats = [pair for pair, qty in Counter(pairs).items() if qty > 1]
        if repeats:
            raise ValueError(f"{path}: duplicated weight/slant in {label}: {repeats}")
        count += len(fonts)
    return len(families), count

def main() -> int:
    try:
        for name, root_tag in FILES:
            families, fonts = check(ROOT / name, root_tag)
            print(f"PASS {name}: {families} families, {fonts} fonts")
    except (ET.ParseError, ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("Static XML check only; no device or signature validation.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
