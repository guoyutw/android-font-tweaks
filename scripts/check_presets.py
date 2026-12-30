#!/usr/bin/env python3
"""Offline stdlib checks only; not an Android runtime/schema/signature test."""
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
        raise ValueError(f"{path}: expected {expected_root}, got {root.tag}")
    families = root.findall("family")
    if not families:
        raise ValueError(f"{path}: no font family")
    names = set()
    total = 0
    key = "name" if expected_root == "fontFamilyUpdateRequest" else "lang"
    for family in families:
        label = (family.get(key) or "").strip()
        if not label or label in names:
            raise ValueError(f"{path}: missing/duplicate {key}: {label!r}")
        names.add(label)
        fonts = family.findall("font")
        if not fonts:
            raise ValueError(f"{path}: empty family {label}")
        pairs = []
        for font in fonts:
            if not (font.get("name") or "").strip():
                raise ValueError(f"{path}: missing font name in {label}")
            try:
                w = int(font.get("weight", ""))
                s = int(font.get("slant", ""))
            except ValueError as exc:
                raise ValueError(f"{path}: invalid weight/slant in {label}") from exc
            if not 1 <= w <= 1000 or s not in (0, 1):
                raise ValueError(f"{path}: out-of-range weight/slant in {label}: {(w, s)}")
            pairs.append((w, s))
        duplicates = [pair for pair, n in Counter(pairs).items() if n > 1]
        if duplicates:
            raise ValueError(f"{path}: duplicate weight/slant in {label}: {duplicates}")
        total += len(fonts)
    return len(families), total

def main() -> int:
    try:
        for name, root_tag in FILES:
            families, fonts = check(ROOT / name, root_tag)
            print(f"PASS {name}: {families} families, {fonts} fonts")
    except (ET.ParseError, ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("Static XML checks only; runtime and signature remain UNKNOWN.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
