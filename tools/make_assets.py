#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL.

Mirrors the real charging-dock UI: dark cyan room, dock arch with the
pet robot asleep on it, battery bars, notebook entry cards.
Deterministic: fixed fictional demo values, no randomness.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

BG = (3, 19, 26)
PANEL = (7, 36, 48)
LINE = (18, 84, 104)
CYAN = (34, 211, 238)
CYAN2 = (103, 232, 249)
TEXT = (207, 250, 254)
MUTED = (143, 199, 212)
RED = (248, 113, 113)
WHITE = (236, 254, 255)

# (id, name, suitability, verdict) — same values as the demo.
ROWS = [
    ("P2", "Allergy-Safe Cat at Home", 73.3, "keep"),
    ("P1", "Harbor Seal at the Clinic", 69.7, "adjust"),
    ("P4", "Care-Home Dog", 63.6, "adjust"),
    ("P6", "Weekend Visitor Cat", 63.1, "adjust"),
    ("P3", "Classroom Dino", 57.7, "adjust"),
    ("P5", "Always-Recording Bird", 30.1, "reconsider"),
]


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        if Path(n).exists():
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()


def dock(d, x, y, s, charge):
    """Charging dock + pet robot, top-left (x, y), scale s, charge 0..4."""
    def R(box, r, **kw):
        d.rounded_rectangle([x + box[0] * s, y + box[1] * s,
                             x + box[2] * s, y + box[3] * s], radius=r * s, **kw)
    def E(box, **kw):
        d.ellipse([x + box[0] * s, y + box[1] * s,
                   x + box[2] * s, y + box[3] * s], **kw)
    d.arc([x + 140 * s, y + 40 * s, x + 500 * s, y + 400 * s], 180, 360,
          fill=CYAN, width=max(3, int(16 * s)))
    d.line([x + 140 * s, y + 220 * s, x + 140 * s, y + 380 * s], fill=CYAN,
           width=max(3, int(16 * s)))
    d.line([x + 500 * s, y + 220 * s, x + 500 * s, y + 380 * s], fill=CYAN,
           width=max(3, int(16 * s)))
    E([305, 28, 335, 58], fill=CYAN)
    R([96, 368, 544, 414], 23, fill=(14, 58, 74))
    R([96, 368, 544, 382], 7, fill=CYAN)
    E([142, 388, 158, 404], fill=CYAN2)
    E([482, 388, 498, 404], fill=(22, 78, 99))
    E([170, 326, 470, 386], fill=(8, 51, 68))
    E([192, 208, 448, 376], fill=WHITE)
    d.polygon([(x + 252 * s, y + 214 * s), (x + 238 * s, y + 172 * s),
               (x + 282 * s, y + 196 * s)], fill=WHITE)
    d.polygon([(x + 388 * s, y + 214 * s), (x + 402 * s, y + 172 * s),
               (x + 358 * s, y + 196 * s)], fill=WHITE)
    d.polygon([(x + 256 * s, y + 206 * s), (x + 248 * s, y + 184 * s),
               (x + 272 * s, y + 198 * s)], fill=CYAN)
    d.polygon([(x + 384 * s, y + 206 * s), (x + 392 * s, y + 184 * s),
               (x + 368 * s, y + 198 * s)], fill=CYAN)
    E([266, 272, 286, 292], fill=(8, 51, 68))
    E([354, 272, 374, 292], fill=(8, 51, 68))
    E([307, 291, 333, 309], fill=CYAN)
    d.arc([x + 296 * s, y + 300 * s, x + 344 * s, y + 336 * s], 15, 165,
          fill=(8, 145, 178), width=max(2, int(6 * s)))
    # battery indicator
    R([508, 150, 594, 194], 12, fill=(4, 32, 43), outline=CYAN, width=3)
    for i in range(4):
        R([518 + i * 20, 160, 532 + i * 20, 184], 4,
          fill=CYAN if i < charge else (22, 78, 99))
    # coiled cable
    d.arc([x + 500 * s, y + 330 * s, x + 600 * s, y + 420 * s], 300, 160,
          fill=CYAN, width=max(2, int(7 * s)))


def frame(w, h, highlight=0, charge=4):
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    d.ellipse([-w * 0.2, -h * 0.45, w * 0.45, h * 0.25], fill=(6, 42, 56))
    d.rounded_rectangle([28, 24, 300, 66], radius=21, outline=LINE, fill=PANEL)
    d.text((48, 34), "ARA 2090", font=font(22, True), fill=TEXT)
    for i, lang in enumerate(["EN", "PT", "ES"]):
        bx = w - 252 + i * 76
        d.rounded_rectangle([bx, 24, bx + 64, 66], radius=21,
                            fill=CYAN if i == 0 else PANEL, outline=LINE)
        d.text((bx + 18, 34), lang, font=font(20, True),
               fill=(8, 51, 68) if i == 0 else TEXT)
    d.text((36, 86), "Robot Pet Notebook", font=font(40, True), fill=TEXT)
    d.text((36, 138), "Therapy & home robot pets: benefit, burden and limits",
           font=font(21), fill=MUTED)
    d.rounded_rectangle([36, 182, 640, 640], radius=28, fill=PANEL, outline=LINE)
    d.text((62, 202), "The robot pet dock", font=font(24, True), fill=TEXT)
    dock(d, 62, 238, 0.86, charge)
    cx = 672
    d.rounded_rectangle([cx, 182, w - 36, 640], radius=28, fill=PANEL, outline=LINE)
    d.text((cx + 26, 202), "Notebook entries", font=font(24, True), fill=TEXT)
    for i, (pid, name, score, verdict) in enumerate(ROWS):
        y = 246 + i * 64
        sel = i == highlight
        d.rounded_rectangle([cx + 22, y, w - 58, y + 54], radius=16,
                            fill=(10, 60, 78) if sel else (5, 28, 38),
                            outline=CYAN if sel else LINE, width=2 if sel else 1)
        d.text((cx + 40, y + 8), f"{pid} · {name}", font=font(19, True), fill=TEXT)
        d.text((cx + 40, y + 32), verdict, font=font(16),
               fill=RED if verdict == "reconsider" else MUTED)
        d.text((w - 140, y + 10), f"{score:.1f}", font=font(28, True), fill=CYAN2)
    d.text((36, h - 44), "127.0.0.1:20900 · fictional demo data · no therapeutic claim",
           font=font(18), fill=MUTED)
    return img


def main():
    ASSETS.mkdir(exist_ok=True)
    frame(1280, 800, highlight=0, charge=4).save(ASSETS / "print.png")
    frames = [frame(960, 600, highlight=i % len(ROWS), charge=1 + i % 4)
              for i in range(12)]
    frames[0].save(ASSETS / "demo.gif", save_all=True, append_images=frames[1:],
                   duration=420, loop=0)
    print("wrote", ASSETS / "print.png", "and", ASSETS / "demo.gif")


if __name__ == "__main__":
    main()
