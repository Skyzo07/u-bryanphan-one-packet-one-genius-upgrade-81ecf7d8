#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.
Deterministic, standard library only, no network.
"""

import os

SENTENCE = (
    "Swirl a spoonful of black garlic oil through the finished bowl until the "
    "broth turns inky, smoky and faintly sweet, like the last ladle from a "
    "ramen shop's midnight pot."
)

# The upgrade: black garlic oil (mayu) — a real ramen-shop finish, buyable in a
# bottle tonight. One spoonful turns the broth inky, smoky and faintly sweet.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
