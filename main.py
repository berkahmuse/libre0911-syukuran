"""Balanced Libre-inspired kitchen perfume, one 20 gram bottle.

Every amount is a multiple of 0.1g, so a kitchen scale can weigh it all.
"""

import pathlib

LINES = [
    "Libre-Inspired Kitchen Perfume (original blend, one 20.0g bottle)",
    "Top: 0.6g lavender, 0.6g mandarin, 0.2g blackcurrant, 0.3g petitgrain.",
    "Heart: 0.5g lavender, 0.4g orange blossom, 0.3g jasmine.",
    "Base: 0.5g musk, 0.3g vanilla, 0.2g cedar, 0.1g ambergris.",
    "Carrier: 16.0g perfumer's alcohol.",
    "1. On a 0.1g kitchen scale, weigh base, heart, then top into a clean glass bottle; add the alcohol last.",
    "2. Cap, shake 30 seconds, and macerate 14 days in a dark cupboard, shaking daily; label the date.",
    "3. Rest 2 days, then spray lightly. Bright citrus-lavender opens, white flowers bloom, and warm vanilla-musk lingers.",
    "Patch test: dab a little inside one elbow, wait 24 hours, and do not wear it if skin stings or reddens.",
]


def entry_text() -> str:
    return "\n".join(LINES)


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) + 1 <= 800, "outside gate 1-800"
    target = pathlib.Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((text + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
