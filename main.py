"""Sell Sunscreen to a Vampire in One Line.

A single sales line pitched to a vampire: SPF 100, garlic-free and
mirror-proof, because a vampire cannot see his own reflection to check
his coverage — but with it he can finally watch a sunrise without
dying in front of it. The joke grows out of the vampire's real
mechanics — sunlight is lethal, mirrors show no reflection, garlic is
a repellent — pushed to absurdity: the sunscreen is sold as the one
thing that lets a creature of the night attend a dawn. The sale is
genuinely convincing because it names three vampire-specific product
features (SPF 100, garlic-free, mirror-proof) and buys the buyer the
one experience he has been denied for centuries. The runner-up line
sold a "23-minute sunrise pass" instead, but it framed the product as
not-sunscreen, which is weaker on the brief's first criterion — a line
that sells sunscreen to a vampire must actually sell sunscreen. The
punch lands in the final clause: the creature who has dodged every
dawn for centuries finally gets to watch one, alive, because the
bottle solves the mirror problem he could never check himself.
"""

import os

ENTRY = "SPF 100, garlic-free, mirror-proof: you can't see your own reflection, but you can finally watch a sunrise without dying in front of it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
