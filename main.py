#!/usr/bin/env python3
"""Emit a home Baccarat Rouge 540-inspired recipe as entry.txt."""

import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

# (material, ml) for the concentrate; stocks are 10% in DPG unless noted.
CONCENTRATE = (
    ("ambroxan", 0.70),
    ("woody-amber/amberwood", 0.40),
    ("synthetic ambergris", 0.08),
    ("saffron accord/safraleine", 0.30),
    ("jasmine absolute", 0.20),
    ("fir balsam", 0.10),
    ("cedarwood", 0.10),
    ("ethyl maltol (sugar-cane note)", 0.10),
    ("oakmoss 1%", 0.02),
)
ALCOHOL_ML = 8.00
CHAR_LIMITS = (1, 1000)


def recipe_lines():
    concentrate_ml = round(sum(ml for _, ml in CONCENTRATE), 2)
    total_ml = concentrate_ml + ALCOHOL_ML
    strength = round(100 * concentrate_ml / total_ml)
    parts = ", ".join(f"{name} {ml:.2f}" for name, ml in CONCENTRATE)
    return [
        "BR540 AT HOME - 10 ml (inspired-by, not commercial formula)",
        "Perfumery supplier: pre-diluted stocks (10% in DPG unless noted), perfumer's alcohol, 1 ml pipettes.",
        f"Concentrate {concentrate_ml:.2f} ml: {parts}.",
        "Blend base-first: ambroxan, amberwood, ambergris, oakmoss, fir, cedar, maltol; jasmine next; saffron last (keeps spice bright). Cap, roll, rest 24 h.",
        f"Add {ALCOHOL_ML:.2f} ml perfumer's alcohol = {total_ml:.2f} ml, {strength}% wearable. Macerate capped, dark, cool 3-4 weeks; shake twice weekly.",
        "Settled, on blotter: no raw alcohol, saffron no longer metallic/separate, jasmine melted into amberwood over sweet fir-cedar. Saffron shouting? Wait a week.",
        "2 sprays, pulse points; don't rub. Store upright, cool, dark, away from flame (flammable). Patch-test; obey supplier/IFRA limits (esp. oakmoss); avoid eyes/broken skin.",
    ]


def build_entry(lines):
    text = "\n".join(lines) + "\n"
    low, high = CHAR_LIMITS
    if not text.strip() or not low <= len(text) <= high:
        raise ValueError(f"entry must be {low}-{high} chars, got {len(text)}")
    return text


def output_dir():
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def emit(text, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    staging = None
    try:
        with NamedTemporaryFile(
            "wb", dir=out_dir, prefix=".entry-", delete=False
        ) as handle:
            staging = Path(handle.name)
            handle.write(text.encode("utf-8"))
        staging.chmod(0o644)
        staging.replace(out_dir / "entry.txt")
    except BaseException:
        if staging is not None:
            staging.unlink(missing_ok=True)
        raise


def main():
    try:
        entry = build_entry(recipe_lines())
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    emit(entry, output_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
