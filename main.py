import os

LINES = [
    "FACE LOCK (never edit): Mara Vale, 34, olive skin, visible pores, oval face 1.35:1, soft-square jaw, almond hazel-green eyes 1 eye-width apart, straight brows, narrow nose, full lower lip, freckled bridge, 3mm mole below left outer eye, centre-part chin-length black bob, silver streak right temple.",
    "STYLE+LIGHT LOCK: photoreal 85mm editorial, fine grain, no filter; palette slate #33424F, teal #1F6F6B, amber #D99A4E; warm 3200K key 45° left, cool 5600K rim back-right, 4:1, shadows right-down, catchlight 10 o'clock.",
    "TEMPLATE: [FACE]+[STYLE+LIGHT] {scene=interior} {pose=3/4, chin level} {wardrobe=teal coat} {camera=85mm eye-level}; negative: lookalike, flipped mole/streak, extra fingers, text.",
    "SCENES: 1 dawn market with oranges; 2 rainy tram window; 3 rooftop greenhouse with herbs. Slots change; face, palette, key/rim never do.",
    "CHECK: pass only if mole/streak sides, eye spacing, jaw, shadow direction, palette and 5-finger hands match; drift = regenerate. Reuse: swap FACE, keep locks.",
]

TEXT = "\n".join(LINES) + "\n"


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
