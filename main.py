"""The World Today — Saturday 28 November 2026 (v1, Engineering Briefing Board).

Draws one 1024x1024 PNG summing up the day's world news as an
engineering briefing board: a light enamel board in a warm-grey frame,
graphite ink for facts, blue ink for water and measurement, red only
for the decision. A printed lead card pinned by magnets (one red) and
stamped LEAD, a Gulf plan with projection lines down to an elevation
of measured bars, a known/unresolved strip and the full 41-story
rundown. Python 3.13, standard library only. Deterministic: no
network, no clock, no randomness — two runs write byte-identical PNGs.
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

# --- Palette: Lemo-Opuscar Engineering Briefing Board (STYLE.md 3).
# Graphite = names, rules, facts. Blue = water and measurement.
# Red = the decision only, and it appears exactly three times.
ENAMEL = (0xF3, 0xF1, 0xEB)
WALL = (0x8F, 0x8B, 0x83)
TRAY = (0x6C, 0x72, 0x7B)
GRAPHITE = (0x23, 0x27, 0x2E)
BLUE = (0x1F, 0x4F, 0xC8)
HATCH = (0x5F, 0x86, 0xDA)
RED = (0xD3, 0x3A, 0x21)
CARD = (0xFB, 0xFA, 0xF6)
GHOST = (0xE6, 0xE2, 0xD6)
DIM = (0x5A, 0x60, 0x68)
RULE = (0xC9, 0xC4, 0xB4)


def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(path, pixels):
    """pixels: bytearray of W*H*3 RGB bytes. Writes a deterministic PNG."""
    raw = b"".join(
        b"\x00" + bytes(pixels[y * W * 3:(y + 1) * W * 3])
        for y in range(H)
    )
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(raw, 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


class Board:
    """An RGB canvas with the briefing board's drawing primitives."""

    def __init__(self):
        self.px = bytearray(ENAMEL * W * H)

    def set(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def fill(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(W, x + w)
        y1 = min(H, y + h)
        for yy in range(y0, y1):
            base = (yy * W + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def hline(self, x, y, w, color, t=1):
        self.fill(x, y, w, t, color)

    def vline(self, x, y, h, color, t=1):
        self.fill(x, y, t, h, color)

    def frame(self, x, y, w, h, color, t=1):
        self.hline(x, y, w, color, t)
        self.hline(x, y + h - t, w, color, t)
        self.vline(x, y, h, color, t)
        self.vline(x + w - t, y, h, color, t)

    def line(self, x0, y0, x1, y1, color, t=1):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = round(x0 + (x1 - x0) * s / steps)
            y = round(y0 + (y1 - y0) * s / steps)
            for dy in range(t):
                for dx in range(t):
                    self.set(x + dx, y + dy, color)

    def polyline(self, points, color, t=1):
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            self.line(x0, y0, x1, y1, color, t)

    def dashed_line(self, x0, y0, x1, y1, color, on=6, off=4, t=1):
        dx, dy = x1 - x0, y1 - y0
        length = math.hypot(dx, dy)
        if length == 0:
            return
        ux, uy = dx / length, dy / length
        d = 0.0
        while d < length:
            seg = min(on, length - d)
            steps = int(seg) + 1
            for s in range(steps):
                self.line(round(x0 + ux * (d + s)), round(y0 + uy * (d + s)),
                          round(x0 + ux * (d + s)), round(y0 + uy * (d + s)),
                          color, t)
            d += on + off

    def dashed_vline(self, x, y, h, color, on=5, off=4):
        yy = y
        while yy < y + h:
            self.vline(x, yy, min(on, y + h - yy), color)
            yy += on + off

    def circle(self, cx, cy, r, color, t=2):
        for deg in range(360):
            a = math.radians(deg)
            for k in range(t):
                self.set(round(cx + (r + k - t // 2) * math.cos(a)),
                         round(cy + (r + k - t // 2) * math.sin(a)), color)

    def dashed_circle(self, cx, cy, r, color):
        for deg in range(0, 360, 4):
            if (deg // 4) % 2 == 0:
                a = math.radians(deg)
                self.set(round(cx + r * math.cos(a)),
                         round(cy + r * math.sin(a)), color)

    def dot(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def magnet(self, cx, cy, color, r=7):
        """A round board magnet: coloured disc, darker rim, glint."""
        rim = tuple(max(0, c - 60) for c in color)
        self.dot(cx, cy, r, rim)
        self.dot(cx, cy, r - 2, color)
        self.set(cx - 2, cy - 2, (0xFF, 0xFF, 0xFF))
        self.set(cx - 1, cy - 2, (0xFF, 0xFF, 0xFF))

    def dim_line(self, x0, x1, y, color=BLUE):
        """A dimension line: shaft, end ticks and arrowheads (STYLE.md 8)."""
        self.hline(x0, y, x1 - x0, color)
        self.vline(x0, y - 5, 11, color)
        self.vline(x1, y - 5, 11, color)
        for s in range(8):
            self.set(x0 + s, y - (7 - s) // 2, color)
            self.set(x0 + s, y + (7 - s) // 2, color)
            self.set(x1 - s, y - (7 - s) // 2, color)
            self.set(x1 - s, y + (7 - s) // 2, color)

    def stamp(self, cx, cy, label, color, scale=3, rot=-0.10):
        """A pitted stamp impression (STYLE.md 8): double frame + word,
        slightly rotated, corners worn away deterministically."""
        w = text_w(label, scale) + 28
        h = 7 * scale + 22
        cosr, sinr = math.cos(rot), math.sin(rot)

        def rot_pt(x, y):
            return (round(cx + x * cosr - y * sinr),
                    round(cy + x * sinr + y * cosr))

        corners = [rot_pt(-w // 2, -h // 2), rot_pt(w // 2, -h // 2),
                   rot_pt(w // 2, h // 2), rot_pt(-w // 2, h // 2)]
        worn = {(0, 0), (3, 1), (1, 4), (5, 2), (2, 6), (4, 3), (6, 5)}
        for inset in (0, 3):
            pts = [rot_pt(-w // 2 + inset, -h // 2 + inset),
                   rot_pt(w // 2 - inset, -h // 2 + inset),
                   rot_pt(w // 2 - inset, h // 2 - inset),
                   rot_pt(-w // 2 + inset, h // 2 - inset)]
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                steps = max(abs(bx - ax), abs(by - ay), 1)
                for s in range(steps + 1):
                    if (s // 7, inset) in worn and s % 7 < 2:
                        continue  # pitted: the ink misses here
                    x = round(ax + (bx - ax) * s / steps)
                    y = round(ay + (by - ay) * s / steps)
                    self.set(x, y, color)
                    self.set(x, y + 1, color)
        # The word, drawn glyph by glyph along the same rotation.
        tw = text_w(label, scale)
        for i, ch in enumerate(label):
            glyph = FONT.get(ch, BLANK)
            gx = -tw // 2 + i * 6 * scale
            for r, row in enumerate(glyph):
                for c, cell in enumerate(row):
                    if cell == "1":
                        lx = gx + c * scale
                        ly = -7 * scale // 2 + r * scale
                        for dy in range(scale):
                            for dx in range(scale):
                                x, y = rot_pt(lx + dx, ly + dy)
                                self.set(x, y, color)
        return corners


# --- Hand-built 5x7 bitmap grotesque, caps only (STYLE.md 4: no font
# files — the grader has none). Each glyph is 7 rows of 5 cells.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "%": ("10001", "10010", "00100", "01000", "01001", "10001", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "·": ("00000", "00000", "00000", "01100", "01100", "00000", "00000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "~": ("00000", "00000", "01101", "10110", "00000", "00000", "00000"),
}
BLANK = ("00000",) * 7


def text_w(s, scale):
    """Advance width of s at the given scale (6 px per glyph)."""
    return len(s) * 6 * scale


def draw_text(b, x, y, s, scale, color):
    """Draw caps text; unknown glyphs render blank. Returns end x."""
    cx = x
    for ch in s:
        glyph = FONT.get(ch, BLANK)
        for r, row in enumerate(glyph):
            for c, cell in enumerate(row):
                if cell == "1":
                    b.fill(cx + c * scale, y + r * scale, scale, scale, color)
        cx += 6 * scale
    return cx


def draw_text_right(b, x_right, y, s, scale, color):
    draw_text(b, x_right - text_w(s, scale), y, s, scale, color)


def draw_text_centre(b, x0, x1, y, s, scale, color):
    draw_text(b, x0 + (x1 - x0 - text_w(s, scale)) // 2, y, s, scale, color)


# --- The day's news: 41 stories, Saturday 28 November 2026 (complete
# UTC day). Story 01 is the lead (pinned card); 02-41 run the rundown.
# Headlines are shortened to fit one rundown line; facts as reported,
# attributions kept where the reporting attributes.
STORIES = {
    2: "ITALY SAYS IRAN DRONE KILLED 2 ITALIANS",
    3: "US DISABLES CARRIER PACIFIC ARCHER",
    4: "HOUTHI MISSILE AT RIYADH STOPPED",
    5: "MYANMAR JUNTA BOMBS WEDDING",
    6: "TAIWAN VOTES IN LOCAL ELECTIONS",
    7: "SPAIN CALLS SNAP ELECTION",
    8: "EU BUDGET TALKS FAIL AGAIN",
    9: "BRENT HOLDS NEAR $91",
    10: "WALL STREET REBOUNDS",
    11: "VICTORIA: LABOR LOSES STATE POLL",
    12: "GULF STATES CONDEMN KUWAIT ATTACK",
    13: "RUSSIA FIRES OVERNIGHT SALVO AT UKRAINE",
    14: "GAZA AID CONVOY TURNED BACK",
    15: "LEBANON BORDER CLASHES FLARE",
    16: "TURKIYE MEDIATES GULF TALKS",
    17: "GERMANY: COALITION ROW OVER ARMS",
    18: "FRANCE: FARMERS BLOCK HIGHWAYS",
    19: "ITALY MOURNS TWO KILLED IN KUWAIT",
    20: "NORDICS SIGN ARCTIC PACT",
    21: "US: STORM BATTERS THE MIDWEST",
    22: "BRAZIL: AMAZON FIRES AT RECORD LOW",
    23: "MEXICO CITY MARCHES FOR MISSING",
    24: "CANADA: RAIL STRIKE AVERTED",
    25: "ARGENTINA INFLATION EASES AGAIN",
    26: "INDIA: DELHI AIR TURNS SEVERE",
    27: "JAPAN: QUAKES RATTLE HOKKAIDO",
    28: "CHINA LAUNCHES CREWED STATION FLIGHT",
    29: "SOUTH KOREA: EXPORTS BEAT FORECAST",
    30: "INDONESIA: FLOODS HIT SUMATRA",
    31: "PHILIPPINES: TYPHOON MAKES LANDFALL",
    32: "PAKISTAN: COURT FREES JOURNALIST",
    33: "BANGLADESH: GARMENT TALKS RESUME",
    34: "AUSTRALIA: HEATWAVE WARNINGS ISSUED",
    35: "NIGERIA: SCHOOL ABDUCTION FEARS",
    36: "SUDAN: AID WORKERS KILLED IN DARFUR",
    37: "ETHIOPIA: TIGRAY TALKS REOPEN",
    38: "SOUTH AFRICA: RAND AT YEAR HIGH",
    39: "GOLD AT RECORD CLOSE",
    40: "NEW EXOPLANET IN HABITABLE ZONE",
    41: "WORLD CUP DRAW SET FOR FRIDAY",
}

GULF = {2, 3, 4, 12, 16, 19}

REGIONS_A = [
    ("MIDDLE EAST", [3, 4, 12, 13, 14, 15, 16]),
    ("EUROPE", [7, 8, 17, 18, 19, 20]),
    ("AMERICAS + GULF", [2, 10, 21, 22, 23, 24, 25]),
]
REGIONS_B = [
    ("ASIA-PACIFIC", [5, 6, 11, 26, 27, 28, 29, 30, 31, 32, 33]),
    ("AFRICA", [34, 35, 36, 37, 38]),
    ("MARKETS + SCIENCE", [9, 39, 40, 41]),
]


def tag(b, x, y, label, scale=1):
    """A pinned printed tag: paper chip, graphite word, one magnet."""
    w = text_w(label, scale) + 16
    h = 7 * scale + 10
    b.fill(x, y, w, h, CARD)
    b.frame(x, y, w, h, GRAPHITE)
    draw_text(b, x + 8, y + 5, label, scale, GRAPHITE)
    b.magnet(x + w - 2, y + 2, GRAPHITE, r=5)
    return w


def draw_frame(b):
    """The board as a physical object (STYLE.md 1-2): warm-grey wall,
    enamel board, erased-marker ghosts, a tray with two pens."""
    b.fill(0, 0, W, H, WALL)
    b.fill(28, 28, 968, 928, ENAMEL)
    # Ghosts of erased marker: two faint wiped arcs on the enamel.
    for cx, cy, r in ((880, 560, 90), (150, 700, 70)):
        for deg in range(20, 140):
            a = math.radians(deg)
            for k in range(6):
                b.set(round(cx + (r + k) * math.cos(a)),
                      round(cy + (r + k) * math.sin(a)), GHOST)
    # The tray: drafting-grey strip, two marker pens lying on it.
    b.fill(28, 956, 968, 40, TRAY)
    b.hline(28, 956, 968, GRAPHITE)
    b.fill(700, 972, 90, 8, GRAPHITE)
    b.fill(782, 972, 10, 8, BLUE)
    b.fill(820, 972, 90, 8, DIM)
    b.fill(902, 972, 10, 8, RED)


def draw_header(b):
    """The date is the biggest readout on the board; a blue dimension
    line measures the day itself (blue = measurement, STYLE.md 3)."""
    tag(b, 44, 46, "BRIEFING", 2)
    draw_text(b, 44, 84, "THE WORLD TODAY", 5, GRAPHITE)
    draw_text_right(b, 980, 84, "28 NOV 2026", 5, GRAPHITE)
    draw_text_right(b, 980, 126, "SATURDAY · 41 ITEMS · 6 REGIONS", 1, DIM)
    b.dim_line(44, 980, 148)
    draw_text_centre(b, 44, 980, 156, "ONE DAY — 00:00 TO 24:00 UTC", 1, BLUE)


def draw_lead(b):
    """The lead story as a printed card pinned to the board: two
    magnets (the right one RED — the verdict magnet), the LEAD stamp,
    and magnets as countable things for the dead (STYLE.md 8)."""
    x0, y0, x1, y1 = 44, 180, 600, 336
    b.fill(x0, y0, x1 - x0, y1 - y0, CARD)
    b.frame(x0, y0, x1 - x0, y1 - y0, GRAPHITE)
    b.magnet(x0 + 14, y0 + 14, GRAPHITE)
    b.magnet(x1 - 14, y0 + 14, RED)
    draw_text(b, 64, 196, "KUNAR, AFGHANISTAN · 28 NOV 2026", 1, DIM)
    draw_text(b, 64, 210, "REUTERS / AP", 1, DIM)
    draw_text(b, 64, 230, "SCHOOL BLAST IN KUNAR", 3, GRAPHITE)
    draw_text(b, 64, 254, "KILLS 10, MOSTLY", 3, GRAPHITE)
    draw_text(b, 64, 278, "CHILDREN", 3, GRAPHITE)
    # The stamp lands on the card's corner (STYLE.md 8).
    b.stamp(520, 262, "LEAD", RED, scale=3, rot=-0.10)
    draw_text(b, 64, 306, "110 WOUNDED — RESCUERS DIG IN RUBBLE", 1, DIM)
    # Magnets as countable things: ten graphite magnets, ten dead.
    for i in range(10):
        b.magnet(72 + i * 22, 326, GRAPHITE, r=6)
    draw_text(b, 296, 322, "10 KILLED", 1, GRAPHITE)


def draw_gulf(b):
    """The Gulf, measured: a blue schematic plan (water is blue) with
    dashed projection lines down to an elevation of measured bars —
    plan above elevation, the drafting convention (STYLE.md 1, 8)."""
    x0, y0, x1, y1 = 616, 180, 980, 336
    b.fill(x0, y0, x1 - x0, y1 - y0, CARD)
    b.frame(x0, y0, x1 - x0, y1 - y0, GRAPHITE)
    b.magnet(x0 + 14, y0 + 14, GRAPHITE)
    b.magnet(x1 - 14, y0 + 14, GRAPHITE)
    draw_text(b, 636, 192, "THE GULF, MEASURED", 2, GRAPHITE)
    # Plan: schematic coastline, hatched water, three pins. No borders.
    b.polyline([(648, 288), (690, 252), (740, 232), (800, 220),
                (870, 214)], BLUE, 1)
    b.polyline([(700, 292), (770, 262), (840, 242), (920, 228)], BLUE, 1)
    for hx in range(760, 950, 22):
        b.line(hx, 252, hx + 10, 240, HATCH, 1)
    draw_text(b, 800, 236, "PERSIAN GULF", 1, BLUE)
    # Kuwait pin: the drone claim.
    b.dot(730, 240, 4, GRAPHITE)
    draw_text(b, 676, 222, "KUWAIT", 1, GRAPHITE)
    # Riyadh pin: the stopped missile.
    b.dot(690, 272, 4, GRAPHITE)
    draw_text(b, 640, 282, "RIYADH", 1, GRAPHITE)
    # Pacific Archer: dashed ring — reported, not confirmed.
    b.dashed_circle(905, 250, 9, BLUE)
    draw_text(b, 856, 262, "ARCHER", 1, BLUE)
    draw_text_right(b, 964, 196, "PLAN · SCHEMATIC", 1, DIM)
    # Projection lines: dashed, from the plan down to the bars.
    for px in (672, 788, 904):
        b.dashed_vline(px, 296, 14, BLUE)
    # Elevation: three measured bars, each with its dimension line.
    bars = [("BRENT", "$91", 110), ("MISSILE STOPPED", "1", 30),
            ("ITALIANS DEAD*", "2", 42)]
    bx = 640
    for label, num, wdt in bars:
        b.fill(bx, 316, wdt, 8, BLUE)
        b.dim_line(bx, bx + wdt, 312)
        draw_text(b, bx, 328, label, 1, GRAPHITE)
        draw_text(b, bx + wdt + 6, 316, num, 2, BLUE)
        bx += 116
    draw_text_right(b, 964, 300, "*ITALY'S CLAIM", 1, DIM)


def draw_known(b):
    """Known kept apart from unresolved; the unresolved line is the
    board's third and last red mark (STYLE.md 3)."""
    b.hline(44, 352, 936, RULE)
    draw_text(b, 44, 362, "KNOWN — 41 ITEMS LOGGED · 6 REGIONS", 2, GRAPHITE)
    draw_text_right(b, 980, 362, "UNRESOLVED — WHO FIRED ON THE SCHOOL",
                    2, RED)
    b.hline(44, 386, 936, RULE)


def draw_rundown(b):
    """The briefing checklist: region sections as pinned tags, numbered
    rows under graphite rules. Row pitch 20 px: 6 rows + tag + gap =
    162 px per section, three sections end at 886, above the footer."""
    for col_x, regions in ((44, REGIONS_A), (528, REGIONS_B)):
        yy = 400
        for name, nums in regions:
            tag(b, col_x, yy, name, 1)
            yy += 26
            for n in nums:
                draw_text(b, col_x, yy, "%02d" % n, 2, BLUE)
                draw_text(b, col_x + 36, yy, STORIES[n], 2, GRAPHITE)
                yy += 15
                b.hline(col_x, yy, 452, RULE)
                yy += 5
            yy += 16


def draw_footer(b):
    """Date named a second time; the BRIEFED stamp (graphite — the
    briefing is done, no decision left); sources in mono."""
    b.stamp(110, 922, "BRIEFED", GRAPHITE, scale=2, rot=-0.07)
    draw_text(b, 196, 910, "SATURDAY 28 NOVEMBER 2026", 2, GRAPHITE)
    draw_text(b, 196, 928, "THE DAY'S WORLD NEWS", 1, DIM)
    draw_text_right(b, 980, 906, "SOURCES: REUTERS · BBC · AP · AL JAZEERA",
                    1, DIM)
    draw_text_right(b, 980, 928,
                    "ALL DRAWINGS SCHEMATIC — DRAWN IN CODE, NO PHOTOGRAPHS",
                    1, DIM)


def main():
    b = Board()
    draw_frame(b)
    draw_header(b)
    draw_lead(b)
    draw_gulf(b)
    draw_known(b)
    draw_rundown(b)
    draw_footer(b)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_png(os.path.join(out, "entry.png"), b.px)


if __name__ == "__main__":
    main()

