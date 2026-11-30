# Draw the Cutest Cat Picture Showdown entry: a tiny ginger kitten wedged
# into a cardboard box, paws draped over the rim, a yarn ball beside it
# and a butterfly on its ear. Rendered at 2x (2048) with Pillow and
# downscaled to 1024x1024 for smooth edges, then saved as entry.png
# (whole PNG, under 1 MiB). Deterministic: fixed palette, fixed geometry,
# no randomness, no network, no clock.
#
#   python3 tools/draw_cat.py
#
# Requires Pillow only at build time; the graded program (main.py) just
# copies the finished entry.png to /output/entry.png.

from PIL import Image, ImageDraw, ImageFilter

S = 2            # supersample factor
W = 1024 * S
H = 1024 * S
OUT = "entry.png"

CREAM = (253, 235, 215)
PEACH = (246, 217, 184)
WARM = (250, 224, 192)
FUR = (247, 201, 139)
FUR_DARK = (232, 168, 92)
FUR_LIGHT = (253, 233, 210)
PINK = (244, 164, 166)
PINK_DEEP = (232, 120, 130)
BROWN = (122, 82, 52)
BOX = (200, 155, 106)
BOX_DARK = (176, 133, 88)
BOX_LIGHT = (216, 174, 126)
BOX_IN = (96, 64, 40)
INK = (74, 52, 38)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def xy(x, y):
    return (x * S, y * S)


def ell(box, fill=None, outline=None, width=1):
    d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
              fill=fill, outline=outline, width=width * S)


def poly(points, fill=None, outline=None):
    d.polygon([(x * S, y * S) for x, y in points], fill=fill, outline=outline)


def rrect(box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
                        radius=rad * S, fill=fill, outline=outline,
                        width=width * S)


def line(points, fill, width=1):
    d.line([(x * S, y * S) for x, y in points], fill=fill, width=width * S)


def arc(box, start, end, fill, width=1):
    d.arc([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
          start, end, fill=fill, width=width * S)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---- background: warm vertical gradient, soft sun glow top-left ----
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=lerp((253, 238, 220), (243, 205, 168), t))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = ImageDraw.Draw(glow)
g.ellipse([-260 * S, -260 * S, 520 * S, 520 * S], fill=(255, 214, 150, 90))
glow = glow.filter(ImageFilter.GaussianBlur(120 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# soft floor band and contact shadow under the box
d.rectangle([0, 928 * S, W, H], fill=(238, 198, 158, 255))
ell((300, 930, 724, 972), fill=(214, 168, 128, 255))

# ---- cardboard box: open flaps, dark interior, front face ----
# back inner wall (the opening the kitten peeks out of)
poly([(272, 640), (752, 640), (724, 712), (300, 712)], fill=BOX_IN)
# open flaps sticking out to the sides
poly([(272, 640), (300, 712), (196, 690), (176, 606)], fill=BOX_LIGHT)
poly([(752, 640), (724, 712), (828, 690), (848, 606)], fill=BOX_LIGHT)
line([(272, 640), (196, 690)], fill=BOX_DARK, width=3)
line([(752, 640), (828, 690)], fill=BOX_DARK, width=3)
# tape strip across the back wall
poly([(486, 640), (538, 640), (534, 712), (490, 712)], fill=(226, 190, 148))

# ---- kitten: ears, head, tabby marks, face ----
# ears (outer fur, then pink inner)
poly([(330, 330), (392, 210), (452, 322)], fill=FUR)
poly([(330, 330), (392, 210), (452, 322)], outline=FUR_DARK)
poly([(352, 312), (392, 232), (430, 308)], fill=PINK)
poly([(672, 330), (610, 210), (572, 322)], fill=FUR)
poly([(672, 330), (610, 210), (572, 322)], outline=FUR_DARK)
poly([(650, 312), (610, 232), (592, 308)], fill=PINK)
# head
ell((282, 240, 742, 700), fill=FUR)
# lighter muzzle / face patch
ell((352, 380, 672, 700), fill=FUR_LIGHT)
# forehead tabby stripes
for x0, x1 in [(452, 478), (498, 526), (544, 572)]:
    poly([(x0, 262), (x1, 262), (x1 - 6, 318), (x0 + 6, 318)], fill=FUR_DARK)
# blush
ell((330, 540, 396, 578), fill=(248, 170, 160, 110))
ell((628, 540, 694, 578), fill=(248, 170, 160, 110))
# eyes: big, round, amber, looking up at the viewer
for ex in (420, 604):
    ell((ex - 56, 400, ex + 56, 512), fill=WHITE)
    ell((ex - 38, 418, ex + 38, 494), fill=(176, 118, 58))
    ell((ex - 20, 436, ex + 20, 476), fill=(58, 38, 24))
    ell((ex - 30, 424, ex - 6, 448), fill=WHITE)
    ell((ex + 12, 468, ex + 24, 480), fill=(255, 255, 255, 220))
    arc((ex - 56, 400, ex + 56, 512), 180, 360, INK, width=4)
# tiny pink nose
poly([(496, 528), (528, 528), (512, 548)], fill=PINK_DEEP)
# mouth: little "w" smile
arc((478, 544, 512, 580), 10, 170, INK, width=4)
arc((512, 544, 546, 580), 10, 170, INK, width=4)
# whiskers (kept short, inside the face)
for wy in (540, 566, 592):
    line([(372, wy), (296, wy - 14)], fill=(120, 88, 66, 170), width=3)
for wy in (540, 566, 592):
    line([(652, wy), (728, wy - 14)], fill=(120, 88, 66, 170), width=3)

# ---- box front face (drawn over the chin) + paws on the rim ----
rrect((250, 700, 774, 950), 14, fill=BOX)
line([(250, 700), (774, 700)], fill=BOX_DARK, width=4)
line([(250, 716), (774, 716)], fill=BOX_LIGHT, width=3)
# little stamped heart on the box front
for hx, hy in [(512, 830)]:
    ell((hx - 26, hy - 14, hx, hy + 10), fill=PINK_DEEP)
    ell((hx, hy - 14, hx + 26, hy + 10), fill=PINK_DEEP)
    poly([(hx - 26, hy + 2), (hx + 26, hy + 2), (hx, hy + 34)], fill=PINK_DEEP)
# front paws draped over the rim
for px in (392, 632):
    ell((px - 62, 668, px + 62, 772), fill=FUR_LIGHT)
    ell((px - 62, 668, px + 62, 772), outline=FUR_DARK)
    line([(px - 20, 742), (px - 20, 768)], fill=FUR_DARK, width=4)
    line([(px + 20, 742), (px + 20, 768)], fill=FUR_DARK, width=4)
    ell((px - 44, 686, px - 8, 716), fill=PINK)
    ell((px + 8, 686, px + 44, 716), fill=PINK)

# ---- yarn ball with a loose strand, bottom right ----
ell((796, 884, 884, 926), fill=(214, 168, 128, 255))
ell((800, 838, 888, 926), fill=(226, 84, 96))
arc((806, 846, 882, 922), 20, 200, (178, 52, 62), width=5)
arc((806, 862, 882, 918), 200, 340, (178, 52, 62), width=5)
arc((818, 846, 872, 900), 100, 280, (240, 130, 140), width=4)
# loose strand curling from the ball toward the box
arc((716, 884, 816, 962), 290, 90, (226, 84, 96), width=5)

# ---- tiny butterfly resting on the left ear ----
bx, by = 396, 196
poly([(bx, by), (bx - 34, by - 26), (bx - 30, by + 8)], fill=(178, 168, 232))
poly([(bx, by), (bx + 34, by - 26), (bx + 30, by + 8)], fill=(178, 168, 232))
poly([(bx, by), (bx - 24, by + 26), (bx - 6, by + 14)], fill=(150, 138, 214))
poly([(bx, by), (bx + 24, by + 26), (bx + 6, by + 14)], fill=(150, 138, 214))
ell((bx - 5, by - 12, bx + 5, by + 14), fill=(74, 52, 38))

# ---- gentle vignette to hold the eye on the kitten ----
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
v = ImageDraw.Draw(vig)
v.ellipse([-140 * S, -140 * S, (1024 + 140) * S, (1024 + 140) * S],
          outline=(120, 70, 40, 70), width=160 * S)
vig = vig.filter(ImageFilter.GaussianBlur(60 * S))
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
import os
print("wrote", OUT, os.path.getsize(OUT), "bytes")



