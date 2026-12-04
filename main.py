#!/usr/bin/env python3
"""World News Digest - Friday, December 4, 2026, in one image.

Entry for make.fun's "Sum up 4 December's world news in one image" bounty
(slug: news-image-20261204). Draws a one-page newspaper-style digest of the
day's main world stories and writes it as a PNG to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only. No network, no clock, no randomness: the picture is a
pure function of the STORIES table below, so two runs write the same bytes.

The headlines are the day's real reporting; the source list lives in the
repository README.
"""

import os
import struct
import zlib

# --------------------------------------------------------------------------
# The day's news: Friday, 4 December 2026 (see README.md for sources).
# (category, headline, one-line summary, accent colour)
# --------------------------------------------------------------------------

STORIES = [
    (
        "UKRAINE",
        "RUSSIAN STRIKE HITS KYIV MALL",
        "FOUR KILLED AT A SHOPPING MALL AS ATTACKS ENTER A THIRD STRAIGHT DAY",
        (31, 78, 140),
    ),
    (
        "CLIMATE",
        "SUPERSIZED EL NINO LASTS INTO 2027",
        "WMO WARNS OF PROLONGED EXTREME-WEATHER RISK AROUND THE WORLD",
        (16, 122, 87),
    ),
    (
        "MIDEAST",
        "SAUDI INTERCEPTS HOUTHI MISSILE",
        "FOUR INJURED BY DEBRIS AFTER THE INTERCEPTION OVER RIYADH",
        (146, 96, 22),
    ),
    (
        "INDIA",
        "PARLIAMENT PASSES WOMEN'S BILLS",
        "RAJYA SABHA BACKS RESERVATION AND DELIMITATION PACKAGE 177-65",
        (178, 84, 24),
    ),
    (
        "TECH",
        "NVIDIA CEO: AI CHIPS DIVERTED",
        "HUANG TELLS SENATE CHIPS WERE SMUGGLED TO CHINA VIA SUPPLY CHAINS",
        (88, 60, 148),
    ),
    (
        "BUSINESS",
        "ANTHROPIC TO OPEN AI LAB IN INDIA",
        "US AI FIRM PLANS AN APPLIED AI LAB FOR EARLY 2027",
        (20, 110, 130),
    ),
    (
        "AFRICA",
        "UN SEEKS $2.8 BILLION FOR AFRICA",
        "GUTERRES APPEALS AS FAMINE RISK GROWS IN THE HORN OF AFRICA",
        (150, 44, 60),
    ),
    (
        "SPORT",
        "GUKESH DRAWS GAME 7 AT CHESS FINAL",
        "CHAMPION ENDS LOSING RUN AGAINST SINDAROV IN GENEVA",
        (70, 100, 40),
    ),
]

DATE_LINE = "FRIDAY, DECEMBER 4, 2026"
TITLE = "WORLD NEWS DIGEST"
KICKER = "THE DAY IN ONE IMAGE"
FOOTER = "SOURCES: THE HINDU - DPA - ECONOMIC TIMES - EDEXLIVE - JAGRAN JOSH"

# --------------------------------------------------------------------------
# A tiny 5x7 bitmap font (uppercase letters, digits, common punctuation).
# Each glyph is 7 rows of 5 pixels, '#' for ink.
# --------------------------------------------------------------------------

FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."),
    "D": ("###..", "#..#.", "#...#", "#...#", "#...#", "#..#.", "###.."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("#####", "....#", "...#.", "..##.", "....#", "#...#", ".###."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": ("..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", "..#..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", "..#..", ".#..."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "/": ("....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."),
    "&": (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".#..#"),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", ".#.##", "#..##"),
    "+": (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    "*": (".....", "..#..", "#.#.#", ".###.", "#.#.#", "..#..", "....."),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
}

GLYPH_W = 5
GLYPH_H = 7


def text_width(text, scale):
    """Pixel width of a line of text at the given integer scale."""
    if not text:
        return 0
    return len(text) * (GLYPH_W + 1) * scale - scale


def wrap(text, scale, max_width):
    """Greedy word wrap: a list of lines no wider than max_width pixels."""
    lines = []
    current = ""
    for word in text.split(" "):
        trial = word if not current else current + " " + word
        if text_width(trial, scale) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


class Canvas:
    """A minimal RGB raster with rectangle and bitmap-text drawing."""

    def __init__(self, width, height, colour):
        self.width = width
        self.height = height
        self.pixels = bytearray(colour) * (width * height)

    def set_pixel(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            at = (y * self.width + x) * 3
            self.pixels[at:at + 3] = bytes(colour)

    def rect(self, x, y, w, h, colour):
        for yy in range(max(0, y), min(self.height, y + h)):
            start = (yy * self.width + max(0, x)) * 3
            end = (yy * self.width + min(self.width, x + w)) * 3
            self.pixels[start:end] = bytes(colour) * ((end - start) // 3)

    def text(self, x, y, text, scale, colour, bold=False):
        """Draw text with its top-left corner at (x, y); returns its width."""
        cursor = x
        for ch in text:
            glyph = FONT.get(ch, FONT[" "])
            for row in range(GLYPH_H):
                for col in range(GLYPH_W):
                    if glyph[row][col] == "#":
                        for dy in range(scale):
                            for dx in range(scale):
                                self.set_pixel(cursor + col * scale + dx,
                                               y + row * scale + dy, colour)
                                if bold:
                                    self.set_pixel(cursor + col * scale + dx + 1,
                                                   y + row * scale + dy, colour)
            cursor += (GLYPH_W + 1) * scale
        return cursor - scale - x

    def text_centred(self, centre_x, y, text, scale, colour, bold=False):
        width = text_width(text, scale) + (scale if bold else 0)
        return self.text(centre_x - width // 2, y, text, scale, colour, bold)


def png_bytes(canvas):
    """Encode the canvas as a PNG (filter 0 scanlines, zlib level 9)."""
    raw = bytearray()
    stride = canvas.width * 3
    for yy in range(canvas.height):
        raw.append(0)
        raw += canvas.pixels[yy * stride:(yy + 1) * stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", canvas.width, canvas.height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


# --------------------------------------------------------------------------
# Layout: a 1024x1024 front page.
# --------------------------------------------------------------------------

PAGE_W = 1024
PAGE_H = 1024
PAPER = (250, 248, 242)
INK = (24, 28, 44)
RED = (178, 34, 52)
CARD = (255, 255, 255)
BORDER = (196, 192, 182)
BODY = (52, 56, 66)
FAINT = (120, 118, 110)


def draw_story(canvas, x, y, w, h, story):
    category, headline, summary, accent = story
    canvas.rect(x, y, w, h, BORDER)
    canvas.rect(x + 1, y + 1, w - 2, h - 2, CARD)
    canvas.rect(x + 1, y + 1, 8, h - 2, accent)
    pad = x + 24
    inner_w = w - 24 - 14
    # Category tag.
    tag_w = text_width(category, 2) + 16
    canvas.rect(pad, y + 14, tag_w, 24, accent)
    canvas.text(pad + 8, y + 19, category, 2, (255, 255, 255), bold=True)
    # Headline (two lines at this size; the stories are written to fit).
    ty = y + 50
    for line in wrap(headline, 4, inner_w)[:2]:
        canvas.text(pad, ty, line, 4, INK, bold=True)
        ty += 34
    # A rule in the accent colour, then the summary.
    canvas.rect(pad, y + 128, inner_w, 2, accent)
    ty = y + 140
    for line in wrap(summary, 2, inner_w)[:2]:
        canvas.text(pad, ty, line, 2, BODY)
        ty += 18


def render():
    canvas = Canvas(PAGE_W, PAGE_H, PAPER)
    # Masthead.
    canvas.rect(0, 0, PAGE_W, 132, INK)
    canvas.text_centred(PAGE_W // 2, 16, KICKER, 2, (196, 200, 214))
    canvas.text_centred(PAGE_W // 2, 44, TITLE, 7, (255, 255, 255), bold=True)
    # Date band.
    canvas.rect(0, 132, PAGE_W, 48, RED)
    canvas.text_centred(PAGE_W // 2, 144, DATE_LINE, 3, (255, 255, 255), bold=True)
    # Story cards: two columns, four rows.
    margin, gap = 24, 12
    card_w = (PAGE_W - 2 * margin - gap) // 2
    top = 194
    card_h = (974 - top - 3 * gap) // 4
    for i, story in enumerate(STORIES):
        cx = margin + (i % 2) * (card_w + gap)
        cy = top + (i // 2) * (card_h + gap)
        draw_story(canvas, cx, cy, card_w, card_h, story)
    # Footer.
    canvas.rect(margin, 986, PAGE_W - 2 * margin, 2, BORDER)
    canvas.text_centred(PAGE_W // 2, 996, FOOTER, 2, FAINT)
    return png_bytes(canvas)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
