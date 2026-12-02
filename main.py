#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe to /output/entry.txt
(1-1000 characters, UTF-8).
"""

import os
import shutil

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
1 lb (454 g) each: flour, soft butter, caster sugar, eggs (8), very ripe bananas (4, skins black). Plus 1 tsp each baking powder and bicarb, a pinch of salt, 1 tsp vanilla.
Oven 170C (325F); butter and line a 23 cm round tin.
1. Cream butter and sugar 4 min till pale. 2. Beat in eggs one by one, then mashed bananas and vanilla. 3. Fold flour, bicarb, powder, salt in two goes; stop at no streaks. 4. Bake 55-65 min till deep gold, skewer leaves moist crumbs, top springs back.
Cool 15 min, slice warm: tender buttery crumb, caramel-banana aroma, toffee-sweet in every bite.
VARIATIONS: 1) Chocolate swirl - marble 100 g dark choc chips in half. 2) Brown-butter pecan - brown butter first, swap 50 g flour for toasted pecans.
TIPS: 1) Moist crumb - bananas must smell of toffee; underripe ones bake dry. 2) Even rise - room-temp eggs and butter; never beat after flour or it tunnels. 3) Banana flavour - mash half, dice the rest: perfume and fruit in every bite."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars"
    # Atomic write: a crash mid-write never leaves a partial entry.txt.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
