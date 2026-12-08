#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

A deterministic program that writes one vivid sentence to
/output/entry.txt: the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl.

The upgrade: char a halved onion and a knob of ginger over an open
flame, then simmer them in the broth. It is a real ramen-shop trick --
the char brings smoke and sweetness, the ginger brings heat -- and a
home cook can do it tonight with what is already in the kitchen. No
egg, no cheese, no chili oil: the bowl is lifted by fire, not by a
topping.

Pure standard library, no network, no randomness: the same sentence
comes out on every run.
"""

import os

LINE = (
    "Hold a halved onion and a knob of ginger over an open flame until "
    "charred at the edges, then simmer them in the broth so the noodles "
    "drink in smoke, sweetness, and depth."
)

MAX_CHARS = 180


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
