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
comes out on every run. After writing, the program reads the file
back and verifies the bytes it wrote match the sentence exactly, so
a partial or failed write can never pass silently.
"""

import hashlib
import os

MAX_CHARS = 180


def build_line() -> str:
    """Assemble the entry sentence from its two clauses."""
    setup = (
        "Hold a halved onion and a knob of ginger over an open flame "
        "until charred at the edges"
    )
    payoff = (
        "then simmer them in the broth so the noodles drink in smoke, "
        "sweetness, and depth."
    )
    return f"{setup}, {payoff}"


def validate(text: str) -> None:
    """Enforce the competition gate: 1-180 chars, one sentence."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    text = build_line()
    validate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt differs from sentence")
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(text)} characters, sha256={digest}")


if __name__ == "__main__":
    main()
