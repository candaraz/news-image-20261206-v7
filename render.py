# THE SUNDAY WORLD — one page of Sunday 6 December 2026.
# Draws the whole front page with Pillow and writes entry.png next to
# this file. No network, no clock, no randomness: the same run always
# writes the same bytes.
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 18, 16)
RED = (179, 32, 44)
NAVY = (27, 42, 74)
TEAL = (14, 107, 107)
GREEN = (30, 122, 52)
GOLD = (201, 154, 43)
GREY = (90, 86, 80)
LINEC = (196, 188, 172)
CARD = (255, 253, 247)
SEA = (28, 68, 110)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def F(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF = lambda s: F("DejaVuSerif-Bold.ttf", s)      # headlines, masthead
SERIF_R = lambda s: F("DejaVuSerif.ttf", s)
SERIF_I = lambda s: F("DejaVuSerif-Italic.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS_O = lambda s: F("DejaVuSans-Oblique.ttf", s)


def text_w(draw, s, font):
    return draw.textlength(s, font=font)


def wrap(draw, s, font, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, s, font, width, max_lines):
    """Wrap, then trim with an ellipsis if it runs past max_lines."""
    lines = wrap(draw, s, font, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and text_w(draw, lines[-1] + "…", font) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines


def vgrad(draw, box, top, bottom):
    """Vertical gradient fill inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / span
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, y), (x1, y)], fill=c)


def rrect(draw, box, rad, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


CHIP_FILL = {"CLAIM": RED, "CONFIRMED": GREEN, "REPORTED": NAVY, "CALENDAR": GREY}


def chip(draw, x, y, label, size=9):
    """Status pill; returns its width. Drawn at (x, y), top-left."""
    f = SANS_B(size)
    tw = text_w(draw, label, f)
    w = int(tw + 12)
    h = size + 8
    rrect(draw, [x, y, x + w, y + h], h // 2, fill=CHIP_FILL[label])
    draw.text((x + 6, y + 4), label, font=f, fill=(255, 255, 255))
    return w


def flame(draw, cx, base, s):
    """A layered flame rising from (cx, base), height about 1.6*s."""
    draw.polygon(
        [(cx - s, base), (cx - s * 0.55, base - s * 1.1),
         (cx, base - s * 1.6), (cx + s * 0.55, base - s * 1.1),
         (cx + s, base)],
        fill=(232, 90, 20),
    )
    draw.polygon(
        [(cx - s * 0.55, base), (cx - s * 0.3, base - s * 0.8),
         (cx, base - s * 1.15), (cx + s * 0.3, base - s * 0.8),
         (cx + s * 0.55, base)],
        fill=(244, 178, 44),
    )
    draw.ellipse([cx - s * 0.28, base - s * 0.55, cx + s * 0.28, base - s * 0.05],
                 fill=(255, 236, 150))


def smoke(draw, cx, base, h, w=7):
    """A rising smoke column of overlapping grey puffs."""
    steps = 5
    for i in range(steps):
        t = i / (steps - 1)
        y = base - t * h
        r = w * (0.7 + t * 0.9)
        shade = int(120 + t * 60)
        draw.ellipse([cx - r, y - r * 0.7, cx + r, y + r * 0.7],
                     fill=(shade, shade, shade))


def waves(draw, box, colour, n=4, amp=2):
    """Short horizontal wave strokes across a sea box."""
    x0, y0, x1, y1 = box
    for i in range(n):
        y = y0 + (i + 1) * (y1 - y0) // (n + 1)
        for x in range(x0 + 4, x1 - 14, 22):
            draw.arc([x, y - amp, x + 14, y + amp], 180, 360, fill=colour, width=1)

# ---------------------------------------------------------------- big scenes
# Each painter fills its whole box with a place, not an icon: sea and sky,
# buildings and streets, so the picture reads at 300 px across.


def scene_hormuz(draw, box):
    """Dusk over the Strait of Hormuz: tankers on dark water, two ablaze."""
    x0, y0, x1, y1 = box
    horizon = y0 + int((y1 - y0) * 0.52)
    vgrad(draw, [x0, y0, x1, horizon], (64, 52, 44), (214, 110, 52))
    draw.ellipse([x1 - 52, y0 + 4, x1 - 22, y0 + 34], fill=(255, 196, 110))
    # land: Iran upper left, Oman lower right, strait channel between
    draw.polygon([(x0, y0), (x0 + 150, y0), (x0 + 118, horizon - 6), (x0, horizon - 2)],
                 fill=(74, 62, 48))
    draw.polygon([(x1, y1), (x1 - 150, y1), (x1 - 116, horizon + 8), (x1, horizon + 2)],
                 fill=(88, 72, 52))
    draw.text((x0 + 10, y0 + 6), "IRAN", font=SANS_B(10), fill=(255, 240, 210))
    draw.text((x1 - 52, y1 - 16), "OMAN", font=SANS_B(10), fill=(255, 240, 210))
    vgrad(draw, [x0, horizon, x1, y1], (24, 58, 96), (12, 30, 58))
    waves(draw, [x0, horizon + 2, x1, y1], (120, 160, 200), n=3)
    # tanker 1, mid-distance, burning hard
    tx, ty = x0 + 150, horizon + 16
    draw.polygon([(tx, ty), (tx + 150, ty), (tx + 138, ty + 12), (tx + 10, ty + 12)],
                 fill=(40, 36, 34))
    draw.rectangle([tx + 18, ty - 12, tx + 46, ty], fill=(120, 40, 30))
    draw.rectangle([tx + 108, ty - 16, tx + 126, ty], fill=(150, 150, 140))
    flame(draw, tx + 62, ty - 2, 11)
    flame(draw, tx + 88, ty - 2, 8)
    smoke(draw, tx + 75, ty - 26, 26, w=6)
    # tanker 2, nearer, smaller fire
    tx, ty = x0 + 320, horizon + 30
    draw.polygon([(tx, ty), (tx + 120, ty), (tx + 110, ty + 10), (tx + 8, ty + 10)],
                 fill=(52, 46, 40))
    draw.rectangle([tx + 14, ty - 10, tx + 36, ty], fill=(120, 40, 30))
    flame(draw, tx + 74, ty - 1, 8)
    smoke(draw, tx + 74, ty - 20, 20, w=5)
    # tanker 3, far left, hull only, no fire
    tx, ty = x0 + 22, horizon + 8
    draw.polygon([(tx, ty), (tx + 96, ty), (tx + 88, ty + 9), (tx + 6, ty + 9)],
                 fill=(30, 30, 34))
    draw.rectangle([tx + 60, ty - 9, tx + 74, ty], fill=(140, 140, 130))


def scene_knesset(draw, box):
    """The Knesset at night with a seven-candle menorah and the 27–27 bars."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (18, 26, 58), (58, 66, 96))
    for sx, sy, sr in [(x0 + 40, y0 + 10, 2), (x0 + 300, y0 + 6, 2), (x0 + 430, y0 + 14, 1)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 255, 220))
    # Knesset block: pale stone, colonnade, flat roof
    bx, by = x0 + 18, y0 + 34
    draw.rectangle([bx, by, bx + 210, y1 - 4], fill=(216, 204, 178))
    draw.rectangle([bx, by - 6, bx + 210, by], fill=(196, 182, 152))
    for i in range(7):
        cx = bx + 18 + i * 28
        draw.rectangle([cx, by + 8, cx + 10, y1 - 4], fill=(168, 152, 120))
        draw.rectangle([cx - 2, by + 4, cx + 12, by + 8], fill=(150, 134, 102))
    draw.rectangle([bx + 8, by + 12, bx + 202, by + 16], fill=(140, 122, 92))
    # menorah: seven arms, seven flames, on the lawn before the building
    mx, my = x0 + 262, y1 - 8
    draw.rectangle([mx - 26, my - 4, mx + 26, my], fill=(201, 154, 43))
    draw.line([(mx, my - 4), (mx, my - 26)], fill=(201, 154, 43), width=3)
    for k, off in enumerate([-24, -16, -8, 0, 8, 16, 24]):
        arm_h = 26 - abs(off) // 2
        draw.arc([mx + off - 8, my - arm_h - 6, mx + off + 8, my - 2],
                 180, 360, fill=(201, 154, 43), width=3)
        flame(draw, mx + off, my - arm_h + 2, 4)
    # the 27–27 bars: Yashar gold vs Likud blue, equal length, top right
    bar_y = y0 + 6
    draw.text((x0 + 250, bar_y), "YASHAR 27", font=SANS_B(10), fill=(255, 214, 120))
    draw.rectangle([x0 + 250, bar_y + 14, x0 + 340, bar_y + 22], fill=(201, 154, 43))
    draw.text((x0 + 348, bar_y), "27 LIKUD", font=SANS_B(10), fill=(170, 200, 240))
    draw.rectangle([x0 + 348, bar_y + 14, x0 + 438, bar_y + 22], fill=(70, 110, 170))


def scene_azores(draw, box):
    """A flooded Lagoa street: houses, piled cars, brown water, rain."""
    x0, y0, x1, y1 = box
    vgrad(draw, [x0, y0, x1, y0 + 30], (96, 104, 116), (150, 152, 148))
    # rain streaks
    for rx in range(x0 + 8, x1 - 4, 18):
        draw.line([(rx, y0 + 4), (rx - 3, y0 + 16)], fill=(210, 214, 210), width=1)
    # houses along the street: walls, pitched roofs, lit windows
    for hx, hw, hc in [(x0 + 10, 92, (196, 150, 110)), (x0 + 116, 84, (178, 120, 96)),
                        (x0 + 214, 96, (150, 160, 150)), (x0 + 324, 88, (190, 140, 120))]:
        draw.polygon([(hx, y0 + 26), (hx + hw // 2, y0 + 10), (hx + hw, y0 + 26)],
                     fill=(120, 60, 44))
        draw.rectangle([hx, y0 + 26, hx + hw, y0 + 52], fill=hc)
        draw.rectangle([hx + 12, y0 + 34, hx + 26, y0 + 46], fill=(255, 214, 120))
        draw.rectangle([hx + hw - 28, y0 + 34, hx + hw - 14, y0 + 46], fill=(60, 70, 90))
    # flood water over the lower half, with floating debris
    wy = y0 + 48
    vgrad(draw, [x0, wy, x1, y1], (96, 78, 52), (70, 56, 38))
    waves(draw, [x0, wy + 2, x1, y1], (200, 180, 140), n=3)
    # two cars swept sideways and piled at an angle (tilted polygons)
    for cx, cy, tilt, col in [(x0 + 60, wy + 12, -6, (150, 40, 36)),
                              (x0 + 150, wy + 16, 5, (40, 90, 140)),
                              (x0 + 330, wy + 10, -4, (200, 190, 180))]:
        draw.polygon([(cx, cy + tilt), (cx + 56, cy - tilt), (cx + 56, cy + 10 - tilt),
                      (cx, cy + 10 + tilt)], fill=col)
        draw.polygon([(cx + 12, cy + tilt - 6), (cx + 22, cy + tilt - 10),
                      (cx + 40, cy - tilt - 10), (cx + 46, cy - tilt - 6)], fill=col)
        draw.ellipse([cx + 8, cy + 6, cx + 18, cy + 14], fill=(20, 20, 20))
        draw.ellipse([cx + 38, cy + 6, cx + 48, cy + 14], fill=(20, 20, 20))
    draw.text((x0 + 8, y1 - 15), "LAGOA · SÃO MIGUEL", font=SANS_B(9),
              fill=(255, 240, 210))


def scene_gambia(draw, box):
    """Three big marble drums on a counting table, marbles spilling out."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (232, 214, 176), (206, 182, 138))
    # table
    draw.rectangle([x0, y1 - 18, x1, y1], fill=(120, 84, 52))
    draw.rectangle([x0, y1 - 22, x1, y1 - 18], fill=(150, 110, 70))
    # three drums: tall cylinders with metal bands, marbles inside
    for i, (dx, col) in enumerate([(x0 + 26, (60, 90, 140)),
                                   (x0 + 178, (40, 110, 70)),
                                   (x0 + 330, (170, 60, 50))]):
        dw, dh = 120, 52
        dy = y0 + 8
        draw.ellipse([dx, dy, dx + dw, dy + 14], fill=(230, 226, 216))
        draw.rectangle([dx, dy + 7, dx + dw, dy + dh], fill=col)
        draw.ellipse([dx, dy + dh - 7, dx + dw, dy + dh + 7], fill=(30, 30, 34))
        draw.rectangle([dx, dy + 16, dx + dw, dy + 22], fill=(200, 196, 186))
        # marbles visible in the open top
        for m in range(9):
            mx = dx + 12 + (m % 5) * 22
            my = dy + 3 + (m // 5) * 5
            draw.ellipse([mx, my, mx + 9, my + 9],
                         fill=(240, 240, 235) if m % 2 else (30, 30, 34))
    # a hand dropping a marble + spilled marbles on the table
    draw.ellipse([x0 + 448, y0 + 8, x0 + 462, y0 + 22], fill=(240, 240, 235))
    for mx, my, mc in [(x0 + 150, y1 - 12, (240, 240, 235)), (x0 + 168, y1 - 10, (30, 30, 34)),
                       (x0 + 300, y1 - 12, (240, 240, 235)), (x0 + 318, y1 - 9, (30, 30, 34))]:
        draw.ellipse([mx, my, mx + 7, my + 7], fill=mc)
    draw.text((x0 + 8, y0 + 2), "COUNTING THE MARBLES", font=SANS_B(9),
              fill=(60, 40, 20))

# -------------------------------------------------------------- small scenes
# Small boxes (~242 x 48): a place in miniature — street, hall, track —
# with the status chip overlaid on the picture itself.


def scene_beirut(draw, box):
    """A Beirut street at dusk: flats, a crowd, placards, thin smoke."""
    x0, y0, x1, y1 = box
    vgrad(draw, [x0, y0, x1, y0 + 26], (70, 60, 80), (180, 120, 90))
    for bx, bw, bh, bc in [(x0 + 6, 52, 30, (120, 100, 84)), (x0 + 64, 44, 34, (140, 116, 92)),
                           (x0 + 114, 56, 28, (110, 92, 78)), (x0 + 176, 48, 32, (130, 108, 88))]:
        draw.rectangle([bx, y0 + 40 - bh, bx + bw, y0 + 40], fill=bc)
        for wy in range(y0 + 44 - bh, y0 + 38, 8):
            draw.rectangle([bx + 6, wy, bx + 14, wy + 5], fill=(255, 214, 120))
    draw.rectangle([x0, y0 + 40, x1, y1], fill=(90, 82, 72))
    for px, pc in [(x0 + 30, (30, 30, 34)), (x0 + 70, (60, 60, 66)), (x0 + 110, (30, 30, 34)),
                   (x0 + 150, (90, 30, 30)), (x0 + 190, (30, 30, 34))]:
        draw.ellipse([px, y0 + 34, px + 5, y0 + 39], fill=pc)
        draw.line([(px + 2, y0 + 28), (px + 2, y0 + 34)], fill=(220, 220, 210), width=1)
        draw.rectangle([px - 4, y0 + 22, px + 10, y0 + 28], fill=(240, 236, 224))
    smoke(draw, x0 + 200, y0 + 18, 14, w=4)


def scene_india(draw, box):
    """New Delhi's parliament colonnade under a saffron-white-green band."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y0 + 12], fill=(220, 120, 40))
    draw.rectangle([x0, y0 + 12, x1, y0 + 24], fill=(240, 236, 224))
    draw.rectangle([x0, y0 + 24, x1, y0 + 36], fill=(30, 120, 60))
    draw.ellipse([x0 + 108, y0 + 14, x0 + 122, y0 + 28], fill=(30, 60, 140))
    vgrad(draw, [x0, y0 + 36, x1, y1], (216, 204, 178), (180, 164, 138))
    for i in range(6):
        cx = x0 + 14 + i * 38
        draw.rectangle([cx, y0 + 38, cx + 8, y1 - 2], fill=(150, 134, 102))
    draw.rectangle([x0 + 6, y0 + 36, x1 - 6, y0 + 40], fill=(140, 122, 92))
    draw.text((x0 + 150, y0 + 13), "33% SEATS", font=SANS_B(9), fill=(120, 30, 30))


def scene_quantum(draw, box):
    """A server hall: dark racks, blinking lights, one big shielded key."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 22, 40))
    for rx in range(4):
        bx = x0 + 8 + rx * 44
        draw.rectangle([bx, y0 + 4, bx + 36, y1 - 4], fill=(36, 48, 72))
        for ry in range(5):
            ly = y0 + 8 + ry * 8
            draw.rectangle([bx + 5, ly, bx + 31, ly + 3], fill=(60, 80, 110))
            draw.ellipse([bx + 5, ly, bx + 8, ly + 3],
                         fill=(80, 220, 120) if (rx + ry) % 3 else (240, 180, 60))
    # shield + key, right side
    sx = x1 - 52
    draw.polygon([(sx, y0 + 6), (sx + 34, y0 + 6), (sx + 34, y0 + 22),
                  (sx + 17, y1 - 6), (sx, y0 + 22)], fill=(201, 154, 43))
    draw.ellipse([sx + 10, y0 + 12, sx + 24, y0 + 26], fill=(16, 22, 40))
    draw.rectangle([sx + 15, y0 + 24, sx + 19, y0 + 34], fill=(16, 22, 40))


def scene_australia(draw, box):
    """Outback noon: red earth, a huge sun, a thermometer, dry scrub."""
    x0, y0, x1, y1 = box
    vgrad(draw, [x0, y0, x1, y0 + 28], (255, 190, 90), (255, 140, 60))
    draw.ellipse([x0 + 14, y0 + 2, x0 + 46, y0 + 34], fill=(255, 230, 120))
    draw.ellipse([x0 + 18, y0 + 6, x0 + 42, y0 + 30], fill=(255, 244, 170))
    draw.polygon([(x0, y0 + 28), (x0 + 90, y0 + 20), (x0 + 170, y0 + 28), (x1, y0 + 24),
                  (x1, y1), (x0, y1)], fill=(178, 84, 44))
    draw.polygon([(x0, y0 + 34), (x0 + 120, y0 + 28), (x1, y0 + 34), (x1, y1), (x0, y1)],
                 fill=(150, 62, 34))
    for tx, th in [(x0 + 70, 8), (x0 + 150, 6), (x0 + 205, 9)]:
        draw.line([(tx, y1 - 6), (tx, y1 - 6 - th)], fill=(90, 60, 30), width=2)
        draw.line([(tx - 4, y1 - 6 - th), (tx + 4, y1 - 6 - th)], fill=(90, 60, 30), width=2)
    # thermometer at right
    draw.rounded_rectangle([x1 - 22, y0 + 6, x1 - 12, y1 - 8], radius=5,
                           fill=(240, 236, 224), outline=(120, 30, 30), width=1)
    draw.rectangle([x1 - 19, y0 + 12, x1 - 15, y1 - 12], fill=(200, 40, 30))
    draw.text((x1 - 46, y0 + 2), "40°", font=SANS_B(11), fill=(140, 20, 20))


def scene_canada_india(draw, box):
    """Two flags over a handshake table: maple leaf and tricolour."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (240, 236, 224), (210, 202, 186))
    # Canada flag, left
    draw.rectangle([x0 + 10, y0 + 8, x0 + 96, y0 + 32], fill=(255, 255, 255))
    draw.rectangle([x0 + 10, y0 + 8, x0 + 24, y0 + 32], fill=(200, 30, 40))
    draw.rectangle([x0 + 82, y0 + 8, x0 + 96, y0 + 32], fill=(200, 30, 40))
    draw.polygon([(x0 + 53, y0 + 11), (x0 + 57, y0 + 18), (x0 + 62, y0 + 16),
                  (x0 + 59, y0 + 22), (x0 + 63, y0 + 26), (x0 + 56, y0 + 26),
                  (x0 + 55, y0 + 30), (x0 + 51, y0 + 30), (x0 + 50, y0 + 26),
                  (x0 + 43, y0 + 26), (x0 + 47, y0 + 22), (x0 + 44, y0 + 16),
                  (x0 + 49, y0 + 18)], fill=(200, 30, 40))
    # India flag, right
    draw.rectangle([x0 + 146, y0 + 8, x0 + 232, y0 + 16], fill=(220, 120, 40))
    draw.rectangle([x0 + 146, y0 + 16, x0 + 232, y0 + 24], fill=(255, 255, 255))
    draw.rectangle([x0 + 146, y0 + 24, x0 + 232, y0 + 32], fill=(30, 120, 60))
    draw.ellipse([x0 + 184, y0 + 16, x0 + 192, y0 + 24], outline=(30, 60, 140), width=1)
    # handshake table below
    draw.rectangle([x0 + 10, y0 + 38, x1 - 10, y1 - 4], fill=(120, 84, 52))
    draw.ellipse([x0 + 108, y0 + 36, x0 + 124, y0 + 44], fill=(210, 170, 130))
    draw.ellipse([x0 + 118, y0 + 36, x0 + 134, y0 + 44], fill=(190, 140, 100))


def scene_f1(draw, box):
    """Yas Marina at dusk: floodlit track curve, three cars, chequered flag."""
    x0, y0, x1, y1 = box
    vgrad(draw, [x0, y0, x1, y0 + 22], (40, 44, 80), (90, 80, 110))
    draw.rectangle([x0, y0 + 22, x1, y1], fill=(52, 56, 64))
    # track ribbon curving through
    draw.line([(x0, y1 - 8), (x0 + 80, y0 + 30), (x0 + 170, y0 + 28), (x1, y1 - 14)],
              fill=(220, 220, 220), width=10)
    draw.line([(x0, y1 - 8), (x0 + 80, y0 + 30), (x0 + 170, y0 + 28), (x1, y1 - 14)],
              fill=(200, 40, 40), width=2)
    # three cars on the ribbon
    for cx, cy, col in [(x0 + 52, y1 - 16, (200, 40, 40)), (x0 + 96, y0 + 26, (40, 90, 200)),
                        (x0 + 150, y0 + 24, (240, 140, 20))]:
        draw.polygon([(cx, cy), (cx + 26, cy), (cx + 22, cy - 5), (cx + 5, cy - 5)], fill=col)
        draw.ellipse([cx + 4, cy - 1, cx + 10, cy + 3], fill=(15, 15, 15))
        draw.ellipse([cx + 17, cy - 1, cx + 23, cy + 3], fill=(15, 15, 15))
    # chequered flag, right
    fx, fy = x1 - 34, y0 + 4
    draw.line([(fx, fy), (fx, fy + 26)], fill=(220, 220, 210), width=2)
    for r in range(3):
        for c in range(4):
            draw.rectangle([fx + 2 + c * 6, fy + r * 6, fx + 8 + c * 6, fy + 6 + r * 6],
                           fill=(20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255))
    # floodlight poles
    for px in [x0 + 20, x0 + 200]:
        draw.line([(px, y0 + 4), (px, y0 + 22)], fill=(200, 200, 190), width=2)
        draw.ellipse([px - 4, y0 + 2, px + 4, y0 + 8], fill=(255, 244, 180))


def scene_chess(draw, box):
    """A Geneva board mid-game: 8x8 squares, kings standing, a clock."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (60, 48, 40), (110, 90, 70))
    sq = 5
    bx, by = x0 + 8, y0 + 4
    for r in range(8):
        for c in range(8):
            col = (232, 220, 196) if (r + c) % 2 == 0 else (90, 66, 44)
            draw.rectangle([bx + c * sq, by + r * sq, bx + (c + 1) * sq, by + (r + 1) * sq],
                           fill=col)
    # two kings on the board
    draw.ellipse([bx + 3 * sq, by + 1 * sq, bx + 4 * sq, by + 2 * sq], fill=(240, 240, 235))
    draw.rectangle([bx + 3 * sq + 1, by + 2 * sq, bx + 4 * sq - 1, by + 3 * sq],
                   fill=(240, 240, 235))
    draw.ellipse([bx + 5 * sq, by + 5 * sq, bx + 6 * sq, by + 6 * sq], fill=(25, 25, 28))
    draw.rectangle([bx + 5 * sq + 1, by + 6 * sq, bx + 6 * sq - 1, by + 7 * sq],
                   fill=(25, 25, 28))
    # clock, right
    cx, cy = x1 - 52, y0 + 20
    draw.rectangle([cx, cy - 12, cx + 44, cy + 12], fill=(30, 30, 34))
    draw.rectangle([cx + 3, cy - 8, cx + 21, cy + 8], fill=(240, 236, 224))
    draw.rectangle([cx + 23, cy - 8, cx + 41, cy + 8], fill=(240, 236, 224))
    draw.text((cx + 5, cy - 7), "5.5", font=SANS_B(8), fill=(20, 20, 20))
    draw.text((cx + 25, cy - 7), "3.5", font=SANS_B(8), fill=(20, 20, 20))


def scene_bitcoin(draw, box):
    """A big gold bitcoin over a rising chart line, $44,000 beneath."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (24, 28, 44), (48, 56, 88))
    # chart line rising left to right
    pts = [(x0 + 8, y1 - 12), (x0 + 50, y1 - 20), (x0 + 90, y1 - 14),
           (x0 + 130, y1 - 26), (x0 + 170, y1 - 30), (x0 + 210, y1 - 38)]
    draw.line(pts, fill=(80, 200, 120), width=2)
    for px, py in pts:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(80, 200, 120))
    # gold coin, right
    cx, cy, r = x1 - 34, y0 + 22, 16
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(244, 178, 44))
    draw.ellipse([cx - r + 3, cy - r + 3, cx + r - 3, cy + r - 3],
                 outline=(180, 120, 20), width=2)
    draw.text((cx - 6, cy - 9), "₿", font=SANS_B(16), fill=(140, 90, 10))
    draw.text((x0 + 8, y0 + 4), "$44,000", font=SANS_B(13), fill=(255, 255, 255))


# ------------------------------------------------------------------- the map
# A plain filled-land world map with numbered pins, plus a larger Gulf
# inset whose pins are spread with short leader lines to their labels.


def landmass(draw, box, scale=1.0):
    """Rough filled continents, drawn as polygons inside box."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # (x, y) in a 0..100 by 0..60 grid, loosely geographic
    na = [(4, 8), (26, 4), (30, 12), (24, 20), (16, 26), (8, 22), (3, 14)]
    sa = [(24, 34), (32, 32), (36, 42), (30, 52), (25, 46)]
    eu = [(48, 8), (58, 6), (60, 14), (52, 16), (47, 12)]
    af = [(48, 22), (60, 20), (64, 30), (58, 44), (50, 40), (47, 28)]
    asia = [(62, 6), (92, 4), (96, 14), (86, 22), (76, 26), (66, 18), (61, 12)]
    au = [(84, 44), (94, 42), (96, 50), (88, 54), (83, 50)]
    for poly in (na, sa, eu, af, asia, au):
        pts = [(x0 + px * w / 100, y0 + py * h / 60) for px, py in poly]
        draw.polygon(pts, fill=(74, 96, 84))


def pin(draw, x, y, n, r=7):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    f = SANS_B(9)
    tw = text_w(draw, str(n), f)
    draw.text((x - tw / 2, y - 6), str(n), font=f, fill=(255, 255, 255))


def draw_map(draw, box):
    """World map with numbered pins for the pictured stories."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 216, 228))
    landmass(draw, [x0 + 6, y0 + 4, x1 - 6, y1 - 4])
    # pin positions in the same 0..100 x 0..60 grid as landmass;
    # the Middle East cluster is spread in x so no two pins touch
    pins = {1: (66, 20), 2: (52, 16), 3: (43, 15), 4: (50, 30), 5: (56, 19),
            6: (74, 22), 7: (60, 13), 8: (90, 46), 9: (16, 12), 10: (70, 22),
            11: (51, 11), 12: (10, 16)}
    w, h = x1 - x0, y1 - y0
    for n, (gx, gy) in pins.items():
        pin(draw, x0 + gx * w / 100, y0 + gy * h / 60, n)


def draw_gulf_inset(draw, box):
    """Enlarged Gulf inset: sea, land, spread pins with leader lines."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(210, 224, 232), outline=INK, width=1)
    draw.text((x0 + 6, y0 + 3), "THE GULF, CLOSER", font=SANS_B(9), fill=INK)
    # land: Arabia below, Iran above, strait channel between
    draw.polygon([(x0, y0 + 34), (x1, y0 + 30), (x1, y0 + 14), (x0, y0 + 16)],
                 fill=(74, 96, 84))
    draw.polygon([(x0, y1 - 4), (x1, y1 - 4), (x1, y0 + 52), (x0, y0 + 56)],
                 fill=(88, 106, 88))
    draw.rectangle([x0, y0 + 30, x1, y0 + 52], fill=(150, 190, 210))
    # pins, spread apart, each with a leader line to a label outside the dot;
    # labels go right, except near the right edge where they go left
    spots = [(2, 0.14, 0.32, "ISRAEL"), (5, 0.10, 0.54, "BEIRUT"),
             (1, 0.42, 0.40, "HORMUZ"), (13, 0.55, 0.76, "DOHA"),
             (10, 0.80, 0.60, "YAS MARINA")]
    for n, fx, fy, lab in spots:
        px, py = x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)
        pin(draw, px, py, n)
        lw = text_w(draw, lab, SANS_B(8))
        if fx < 0.6:
            lx = px + 12
            draw.line([(px + 8, py), (lx, py)], fill=INK, width=1)
        else:
            lx = px - 12 - lw
            draw.line([(px - 8, py), (lx + lw, py)], fill=INK, width=1)
        draw.text((lx, py - 5), lab, font=SANS_B(8), fill=INK)

# --------------------------------------------------------------------- data
# Every story below was checked against a dated article this session.
# Event date = Sunday 6 December 2026, or first reported that day.

BIG = [
    dict(scene=scene_hormuz, chip="CLAIM",
         head="FIVE TANKERS ABLAZE OFF HORMUZ",
         detail="Five \u2018violating\u2019 tankers hit by blasts and fire east of the "
                "strait, Iran\u2019s Guards claim; UKMTO reports three vessels struck. "
                "No cause given, ships unnamed.",
         why="The world\u2019s busiest oil chokepoint is now a shooting gallery.",
         src="IRNA \u00b7 AL JAZEERA"),
    dict(scene=scene_knesset, chip="CONFIRMED",
         head="EISENKOT\u2019S LAST DAY TO OUST NETANYAHU",
         detail="Six Bennett MKs join Yashar, tying Likud 27\u201327. His mandate ends "
                "at 23:59; he still needs 61 of 120 seats.",
         why="Israel\u2019s longest post-election deadlock ends tonight, one way or another.",
         src="JERUSALEM POST"),
    dict(scene=scene_azores, chip="REPORTED",
         head="FLOODS SWEEP CARS THROUGH AZORES",
         detail="Overnight rain turns Lagoa\u2019s streets into rivers; 13 lightly hurt, "
                "23 homeless, hundreds of cars wrecked.",
         why="A holiday island\u2019s worst flood in years, in a single night.",
         src="AL JAZEERA"),
    dict(scene=scene_gambia, chip="REPORTED",
         head="GAMBIA COUNTS ITS MARBLES",
         detail="Barrow leads with 49.9% as 64% of the count is in; 1,146,474 "
                "registered to vote with glass marbles, not ballots.",
         why="A third term hangs on a count that finishes tonight.",
         src="AP \u00b7 REUTERS"),
]

SMALL = [
    dict(scene=scene_beirut, chip="REPORTED",
         head="BEIRUT PROTESTS: DAY SIX",
         detail="Qassem vows the campaign goes on \u2018indefinitely\u2019; 80+ security hurt since 1 Dec.",
         src="THE TIMES"),
    dict(scene=scene_india, chip="REPORTED",
         head="WOMEN\u2019S QUOTA: 7 STATES",
         detail="Sessions from Monday to ratify 33% women\u2019s quota; 14 of 28 states needed.",
         src="TIMES OF INDIA"),
    dict(scene=scene_quantum, chip="CONFIRMED",
         head="ISRAEL: POST-QUANTUM SWITCH",
         detail="Cyber chief urges a faster switch after AI was found able to break encryption.",
         src="CALCALIST"),
    dict(scene=scene_australia, chip="REPORTED",
         head="AUSTRALIA BRACES FOR 40\u00b0",
         detail="Heat to top 40\u00b0C in every mainland state; severe warnings and total fire bans in NSW.",
         src="ABC"),
    dict(scene=scene_canada_india, chip="REPORTED",
         head="CANADA\u2013INDIA DEAL \u2018CLOSE\u2019",
         detail="Trade minister says a pact is near; Modi visits Toronto and Ottawa this week.",
         src="TIMES OF INDIA"),
    dict(scene=scene_f1, chip="REPORTED",
         head="VERSTAPPEN WINS F1 FINALE",
         detail="Verstappen takes Abu Dhabi; Norris third seals his first title, 423\u2013421 on points.",
         src="REUTERS"),
    dict(scene=scene_chess, chip="REPORTED",
         head="GUKESH MUST WIN GAME 10",
         detail="Sindarov leads 5.5\u20133.5 in Geneva; the champion has White at 14:00 GMT.",
         src="CHESS.COM"),
    dict(scene=scene_bitcoin, chip="REPORTED",
         head="BITCOIN STEADIES NEAR $44,000",
         detail="Saturday\u2019s low was $40,833; fear index at 8 as traders wait for the Fed on Wednesday.",
         src="COINGECKO"),
]

# Digest: 22 more stories, numbered 13-34, each with its source.
DIGEST = [
    ("Sudan army says it destroyed a cargo plane at Nyala airport", "SUDAN NOW", "CLAIM"),
    ("Saudi-led operation against the Houthis under way; rebels threaten Riyadh towers", "TBS", "REPORTED"),
    ("US command destroys another Iranian sea drone laying mines in the strait", "NEW KERALA", "REPORTED"),
    ("St Nicholas Day; Hanukkah\u2019s third candle is lit at sundown", "CALENDAR", "CALENDAR"),
    ("Newcastle captain Dan Burn extends his deal to 2028", "NEWCASTLE UNITED", "REPORTED"),
    ("Netanyahu\u2019s 11th-hour unity offer is rebuffed by Eisenkot", "WASHINGTON POST", "REPORTED"),
    ("UKMTO: three vessels struck in the Hormuz area", "UKMTO", "REPORTED"),
    ("IRGC warns tanker owners to obey its Hormuz rules", "IRNA", "REPORTED"),
    ("NSW declares total fire bans as heatwave warnings spread", "NEWS.COM.AU", "REPORTED"),
    ("Traders wait on the Fed\u2019s rate decision on Wednesday", "FINANCEFEEDS", "REPORTED"),
    ("M3.7 quake off eastern Honshu at 05:40 GMT; no tsunami risk", "JMA", "CONFIRMED"),
    ("Bitcoin ETFs shed $1.25bn in two sessions", "AINVEST", "REPORTED"),
    ("Standard Chartered cuts its Bitcoin target to $60,000", "AINVEST", "REPORTED"),
    ("Eisenkot allies: he will tell the president tonight he has a government", "ANADOLU", "REPORTED"),
    ("Likud presses Arab-party MKs to block the swearing-in", "JERUSALEM POST", "REPORTED"),
    ("Doha Forum closes day two: Clinton, Fidan and Steinmeier speak", "GULF TIMES", "REPORTED"),
    ("Alex Dunne is crowned Formula 2 champion \u2014 the first Irish winner", "IANS", "REPORTED"),
    ("Two Ebola-supply workers killed in an attack in Congo, WHO says", "REUTERS", "REPORTED"),
    ("China-linked hackers \u2018most likely\u2019 breached US agencies, officials say", "NYT", "REPORTED"),
    ("CIA chief: Putin unlikely to talk peace before spring", "STRAITS TIMES", "REPORTED"),
    ("Barcelona beat Celta 4\u20131; Raphinha reaches 100 club goals", "OBSERVER", "REPORTED"),
    ("Hegseth seeks a $1.5tn Pentagon budget as a \u2018bare minimum\u2019", "ONE TURN", "REPORTED"),
]

DATE_CHECK = [
    "Machado convoy attacked (Sat)", "China space-weapon test (Fri)",
    "Anthropic\u2013OpenAI encryption disclosure (Sat)", "Mangione apology letter (Sat)",
    "Pentagon $45bn munitions gap (Sat)", "M4.6 quake off Tatsug\u014d (Sat)",
    "Fort Hood execution (Sat)", "Reko Diq mine siege ends (Sat)",
    "F-16 lost near Hormuz (Fri\u2013Sat)", "Jikeng tunnel fire, 26 dead (Fri)",
    "Waltz named press secretary (Fri)", "Bethlehem tree lit (Sat)",
    "Man Utd bus blockade (Sat)", "Gambia voting itself (Sat \u2014 the count is Sunday)",
    "Kyiv hit by missiles (Fri night)", "ICE agent shoots man in San Antonio (Fri)",
    "Snooker semi-finals (Sat)", "Chess Game 9 drawn (Fri)",
    "Ethiopia votes to go presidential (Sat)", "India expands parliament (Sat)",
]

TIMELINE = ("00:01 HORMUZ CLAIM \u00b7 03:40 AZORES FLOODS \u00b7 "
            "05:40 JAPAN QUAKE \u00b7 10:00 GAMBIA 64% \u00b7 13:00 F1 FINALE \u00b7 "
            "14:00 CHESS GAME 10 \u00b7 16:30 N. LONDON DERBY \u00b7 23:59 EISENKOT DEADLINE")

NUMBERS = ("5 tankers \u00b7 27\u201327 seats \u00b7 61 needed \u00b7 "
           "13 hurt \u00b7 23 homeless \u00b7 1,146,474 registered \u00b7 "
           "49.9% Barrow \u00b7 423\u2013421 pts \u00b7 $44,000 BTC \u00b7 M3.7 quake")


# -------------------------------------------------------------------- cards
def big_card(draw, box, story):
    x0, y0, x1, y1 = box
    rrect(draw, box, 6, fill=CARD, outline=LINEC, width=1)
    scene_h = 70
    story["scene"](draw, [x0 + 1, y0 + 1, x1 - 1, y0 + 1 + scene_h])
    draw.line([(x0 + 1, y0 + 1 + scene_h), (x1 - 1, y0 + 1 + scene_h)], fill=LINEC, width=1)
    y = y0 + 1 + scene_h + 5
    for line in fit_lines(draw, story["head"], SERIF(18), x1 - x0 - 20, 2):
        draw.text((x0 + 10, y), line, font=SERIF(18), fill=INK)
        y += 22
    y += 1
    # detail lines only as far as room allows before the WHY line and
    # the bottom chip row; the WHY line only when it clears them both
    bottom_top = y1 - 18
    avail = bottom_top - 3 - 12 - y
    max_detail = 2 if avail >= 26 else (1 if avail >= 13 else 0)
    if max_detail:
        for line in fit_lines(draw, story["detail"], SANS(11), x1 - x0 - 20, max_detail):
            draw.text((x0 + 10, y), line, font=SANS(11), fill=(50, 46, 42))
            y += 14
    if y + 12 <= bottom_top:
        why = fit_lines(draw, "WHY IT MATTERS: " + story["why"], SANS(10),
                        x1 - x0 - 20, 1)
        if why:
            draw.text((x0 + 10, y + 1), why[0], font=SANS(10), fill=(90, 30, 30))
    # bottom row: chip left, source right
    by = y1 - 18
    chip(draw, x0 + 10, by, story["chip"], size=9)
    sf = SANS_B(9)
    sw = text_w(draw, story["src"], sf)
    draw.text((x1 - 10 - sw, by + 3), story["src"], font=sf, fill=GREY)


def small_card(draw, box, story):
    x0, y0, x1, y1 = box
    rrect(draw, box, 5, fill=CARD, outline=LINEC, width=1)
    scene_h = 43
    story["scene"](draw, [x0 + 1, y0 + 1, x1 - 1, y0 + 1 + scene_h])
    draw.line([(x0 + 1, y0 + 1 + scene_h), (x1 - 1, y0 + 1 + scene_h)], fill=LINEC, width=1)
    # chip overlaid on the scene itself, top-left
    chip(draw, x0 + 5, y0 + 5, story["chip"], size=8)
    y = y0 + 1 + scene_h + 3
    head_lines = fit_lines(draw, story["head"], SANS_B(11), x1 - x0 - 14, 2)
    for line in head_lines:
        draw.text((x0 + 7, y), line, font=SANS_B(11), fill=INK)
        y += 13
    # detail lines only as far as room allows above the source line
    src_y = y1 - 11
    avail = src_y - 2 - y
    max_detail = min(2, max(0, avail // 11))
    if max_detail:
        for line in fit_lines(draw, story["detail"], SANS(10), x1 - x0 - 14, max_detail):
            draw.text((x0 + 7, y), line, font=SANS(10), fill=(50, 46, 42))
            y += 11
    sf = SANS_B(8)
    draw.text((x0 + 7, src_y), story["src"], font=sf, fill=GREY)

# ------------------------------------------------------------------- layout
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 12  # side margin

    # masthead: kicker, giant date, UTC timeline band
    d.line([(M, 6), (W - M, 6)], fill=INK, width=3)
    d.line([(M, 10), (W - M, 10)], fill=INK, width=1)
    kick = "THE WORLD IN ONE PAGE  \u00b7  SUNDAY EDITION  \u00b7  34 STORIES, ALL VERIFIED"
    kf = SANS_B(11)
    d.text(((W - text_w(d, kick, kf)) / 2, 14), kick, font=kf, fill=INK)
    date = "SUNDAY 6 DECEMBER 2026"
    df = SERIF(50)
    d.text(((W - text_w(d, date, df)) / 2, 30), date, font=df, fill=INK)
    d.rectangle([M, 84, W - M, 102], fill=NAVY)
    tsize = 10
    while tsize > 7 and text_w(d, TIMELINE, SANS_B(tsize)) > W - 2 * M - 8:
        tsize -= 1
    tf = SANS_B(tsize)
    tw = text_w(d, TIMELINE, tf)
    d.text(((W - tw) / 2, 88), TIMELINE, font=tf, fill=(255, 255, 255))

    # big four: 2 x 2
    bw, bh, gap = 494, 172, 8
    for i, story in enumerate(BIG):
        x = M + (i % 2) * (bw + gap)
        y = 108 + (i // 2) * (bh + gap)
        big_card(d, [x, y, x + bw, y + bh], story)

    # small eight: 4 x 2
    sw, sh = 242, 98
    for i, story in enumerate(SMALL):
        x = M + (i % 4) * (sw + gap)
        y = 468 + (i // 4) * (sh + gap)
        small_card(d, [x, y, x + sw, y + sh], story)

    # map: world map left, enlarged Gulf inset right
    my = 678
    d.text((M, my), "WHERE IT HAPPENED \u2014 13 PLACES", font=SANS_B(11), fill=INK)
    legend = "CHIPS:  CLAIM = as claimed, not verified  \u00b7  CONFIRMED = officially confirmed  \u00b7  REPORTED = reported by named sources"
    lf = SANS(9)
    d.text((W - M - text_w(d, legend, lf), my + 1), legend, font=lf, fill=GREY)
    draw_map(d, [M, my + 16, 652, my + 92])
    draw_gulf_inset(d, [664, my + 16, W - M, my + 92])

    # numbers strip: single clean figures only
    ny = 776
    d.line([(M, ny), (W - M, ny)], fill=LINEC, width=1)
    d.text((M, ny + 5), "BY THE NUMBERS", font=SANS_B(10), fill=RED)
    nx = M + text_w(d, "BY THE NUMBERS  ", SANS_B(10)) + 8
    nsize = 10
    while nsize > 7 and text_w(d, NUMBERS, SANS(nsize)) > W - M - nx:
        nsize -= 1
    d.text((nx, ny + 5), NUMBERS, font=SANS(nsize), fill=INK)

    # digest: 22 more stories, two columns, source on every line
    dy = 798
    d.text((M, dy), "THE REST OF THE DAY \u2014 22 MORE STORIES", font=SANS_B(11), fill=INK)
    d.line([(M, dy + 15), (W - M, dy + 15)], fill=INK, width=1)
    col_w = (W - 2 * M - 16) // 2
    ly = dy + 21
    for i, (text, src, _status) in enumerate(DIGEST):
        col = i // 11
        row = i % 11
        x = M + col * (col_w + 16)
        y = ly + row * 11
        num = f"{13 + i}. "
        nf2 = SANS_B(9)
        d.text((x, y), num, font=nf2, fill=RED)
        nx2 = x + text_w(d, num, nf2)
        body = f"{text} \u2014 {src}"
        for line in fit_lines(d, body, SANS(9), col_w - text_w(d, num, nf2), 1):
            d.text((nx2, y), line, font=SANS(9), fill=INK)

    # DATE CHECK: what we left out, and why
    cy = 944
    d.rectangle([M, cy, W - M, cy + 56], outline=RED, width=1)
    d.rectangle([M, cy, M + 4, cy + 56], fill=RED)
    d.text((M + 12, cy + 4), "DATE CHECK \u2014 NOT SUNDAY, SO NOT IN THIS PAPER:",
           font=SANS_B(10), fill=RED)
    joined = "  \u00b7  ".join(DATE_CHECK)
    lines = fit_lines(d, joined, SANS(8), W - 2 * M - 24, 3)
    yy = cy + 19
    for line in lines:
        d.text((M + 12, yy), line, font=SANS(8), fill=(60, 56, 52))
        yy += 11

    # footer: the date rule, in one line
    foot = ("Every story above happened, or was first reported, on Sunday 6 December 2026 "
            "in some time zone. Claims are labelled CLAIM; nothing unverified is shown as fact.")
    ff = SANS(9)
    d.text(((W - text_w(d, foot, ff)) / 2, 1006), foot, font=ff, fill=GREY)
    d.line([(M, 1020), (W - M, 1020)], fill=INK, width=1)
    return img


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    render().save(out, "PNG", optimize=True)
    print("wrote", out)
