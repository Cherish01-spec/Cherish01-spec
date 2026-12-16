from PIL import Image, ImageOps
from svg_common import ROOT, rect, group

# Five columns by seven rows. Each integer encodes one row, left to right.
FONT = {
    "C": [15, 16, 16, 16, 16, 16, 15],
    "H": [17, 17, 17, 31, 17, 17, 17],
    "E": [31, 16, 16, 30, 16, 16, 31],
    "R": [30, 17, 17, 30, 20, 18, 17],
    "I": [31, 4, 4, 4, 4, 4, 31],
    "S": [15, 16, 16, 14, 1, 1, 30],
    "K": [17, 18, 20, 24, 20, 18, 17],
    "U": [17, 17, 17, 17, 17, 17, 14],
    "M": [17, 27, 21, 21, 17, 17, 17],
    "A": [14, 17, 17, 31, 17, 17, 17],
    "T": [31, 4, 4, 4, 4, 4, 4],
    "P": [30, 17, 17, 30, 16, 16, 16],
    "Y": [17, 17, 10, 4, 4, 4, 4],
}


def render(c):
    with Image.open(ROOT / "source-photo.png") as image:
        photo = ImageOps.fit(
            image.convert("RGB"),
            (40, 40),
            bleed=0.055,
            centering=(0.5, 0.25),
            method=Image.Resampling.LANCZOS,
        )
    body = c.text(24, 34, "@Cherish01-spec", 21, c.accent, True, mono=True)
    body += c.text(816, 34, "AI/ML Developer", 21, c.muted, True, "end", True)
    diagonals = [""] * 79
    for y in range(40):
        for x in range(40):
            color = "#%02x%02x%02x" % photo.getpixel((x, y))
            diagonals[x + y] += rect(24 + x * 7, 54 + y * 7, 6.65, 6.65, color, 0.8)
    body += "".join(group(row, i * 0.022, "fade") for i, row in enumerate(diagonals))
    letters = [""] * 47
    for y in range(25):
        for x in range(47):
            a, b = 329 + x * 10.4, 65 + y * 10.4
            a, b = round(a, 1), round(b, 1)
            body += rect(a, b, 8.5, 8.5, c.blue[0], 1.6)
            word = ["CHERISH", "KUMAR", "SATPATHY"][y // 9]
            if (
                y % 9 < 7
                and x // 6 < len(word)
                and x % 6 < 5
                and FONT[word[x // 6]][y % 9] & (16 >> (x % 6))
            ):
                letters[x] += rect(
                    a, b, 8.5, 8.5, [c.ink, c.accent, c.blue[2]][y // 9], 1.6
                )
    body += "".join(
        group(col, 0.45 + i * 0.043, "fade") for i, col in enumerate(letters)
    )
    return c.svg("Cherish Kumar Satpathy", body, 358, 18)
