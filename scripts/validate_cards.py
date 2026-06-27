#!/usr/bin/env python3
import json
import sys

LIMITS = {
    "main_copy": 14,
    "sub_copy": 28,
    "conclusion": 28,
    "points_total": 140,
}

BANNED = [
    "赋能", "颠覆", "重塑", "引爆", "众所周知", "随着时代发展",
    "干货满满", "一文看懂", "首先", "其次", "最后"
]


def text_len(value):
    return len(str(value).strip())


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_cards.py cards.json")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        cards = json.load(f)

    ok = True
    for i, c in enumerate(cards, 1):
        if text_len(c.get("main_copy", "")) > LIMITS["main_copy"]:
            ok = False
            print(f"Card {i} main_copy too long")
        if text_len(c.get("sub_copy", "")) > LIMITS["sub_copy"]:
            ok = False
            print(f"Card {i} sub_copy too long")
        if text_len(c.get("conclusion", "")) > LIMITS["conclusion"]:
            ok = False
            print(f"Card {i} conclusion too long")

        points = c.get("points", [])
        if isinstance(points, list):
            points_text = " ".join(map(str, points))
        else:
            points_text = str(points)
        if text_len(points_text) > LIMITS["points_total"]:
            ok = False
            print(f"Card {i} points too long")

        full_text = " ".join([
            str(c.get("main_copy", "")),
            str(c.get("sub_copy", "")),
            points_text,
            str(c.get("conclusion", "")),
        ])
        for word in BANNED:
            if word in full_text:
                ok = False
                print(f"Card {i} contains banned word: {word}")

    if ok:
        print("Passed: card copy fits the image-card limits.")


if __name__ == "__main__":
    main()
