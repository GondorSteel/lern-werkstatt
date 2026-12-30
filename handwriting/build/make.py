"""Generate Schönschrift reference + practice PDFs (A4, 4-line ruling).

Usage: python make.py STYLE   (STYLE = LA | SAS | VA | Grund)
Reads fonts from /fonts, writes PDFs to /home/app/out.
"""
import sys
from fontTools.ttLib import TTFont
from weasyprint import HTML

STYLE = sys.argv[1] if len(sys.argv) > 1 else "LA"
NAMES = {
    "LA": "Lateinische Ausgangsschrift",
    "SAS": "Schulausgangsschrift",
    "VA": "Vereinfachte Ausgangsschrift",
    "Grund": "Grundschrift",
}
FONT = f"/fonts/{STYLE}.ttf"

# Ruling in mm: ascender band, x-height band, descender band
BAND = 4.0
ROW_H = BAND * 3
ROW_GAP = 3.0

tt = TTFont(FONT)
upm = tt["head"].unitsPerEm
xh = tt["OS/2"].sxHeight / upm
asc = tt["hhea"].ascent / upm
desc = -tt["hhea"].descent / upm
GAP = tt["hhea"].lineGap / upm
FS = BAND / xh  # font-size in mm so x-height == one band
LH = (asc + desc) * FS  # line box height (mm)
BASE_IN_LINE = asc * FS  # baseline offset from top of line box
TOP = 2 * BAND - BASE_IN_LINE  # span top so baseline lands on the baseline rule

CSS = f"""
@font-face {{ font-family: S; src: url('file://{FONT}'); font-weight: 100 900; }}
@page {{ size: A4; margin: 14mm 15mm 12mm 15mm; }}
body {{ font-family: sans-serif; margin: 0; color: #222; }}
h1 {{ font-size: 15pt; margin: 0 0 1mm 0; }}
.sub {{ font-size: 8.5pt; color: #666; margin-bottom: 2mm; }}
.meta {{ font-size: 9.5pt; margin: 2mm 0 5mm 0; }}
.meta span {{ display: inline-block; border-bottom: 0.3mm solid #444; width: 70mm; margin-right: 8mm; }}
.sec {{ font-size: 9pt; font-weight: bold; color: #555; margin: 3mm 0 1mm 0; }}
.page {{ page-break-after: always; }}
.page:last-child {{ page-break-after: auto; }}
.row {{ position: relative; height: {ROW_H}mm; margin-bottom: {ROW_GAP}mm; width: 180mm; }}
.row svg {{ position: absolute; left: 0; top: 0; }}
.txt {{ position: absolute; left: 2mm; top: {TOP}mm; white-space: pre;
        font-family: S; font-size: {FS}mm; line-height: {LH}mm; font-weight: 400;
        font-kerning: normal; font-variant-ligatures: common-ligatures contextual; }}
.m {{ color: #111; }}
.t {{ color: #b8b8b8; }}
.big .txt {{ }}
"""


def ruling_svg():
    w, h, b = 180, ROW_H, BAND
    return (
        f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
        f'<rect x="0" y="{b}" width="{w}" height="{b}" fill="#eef3fa"/>'
        f'<line x1="0" y1="0" x2="{w}" y2="0" stroke="#9db4d4" stroke-width="0.2" stroke-dasharray="1.2 1"/>'
        f'<line x1="0" y1="{b}" x2="{w}" y2="{b}" stroke="#7d9cc6" stroke-width="0.25"/>'
        f'<line x1="0" y1="{2*b}" x2="{w}" y2="{2*b}" stroke="#c0392b" stroke-width="0.4"/>'
        f'<line x1="0" y1="{3*b}" x2="{w}" y2="{3*b}" stroke="#9db4d4" stroke-width="0.2" stroke-dasharray="1.2 1"/>'
        "</svg>"
    )


RULING = ruling_svg()


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def row(*parts):
    if not parts:
        return f'<div class="row">{RULING}</div>'
    """parts: (class, text) tuples laid out in one run so joins stay intact."""
    inner = "".join(f'<span class="{c}">{esc(t)}</span>' for c, t in parts)
    return f'<div class="row">{RULING}<div class="txt">{inner}</div></div>'


def header(title, sub=""):
    return (
        f"<h1>{title}</h1><div class='sub'>{NAMES[STYLE]} · {sub}</div>"
        "<div class='meta'>Name: <span></span>Datum: <span style='width:40mm'></span></div>"
    )


def practice_row(unit, sep=" ", n_model=1, n_trace=4):
    """Model in black, then grey tracing, then empty line to write on."""
    parts = [("m", unit + sep)]
    parts.append(("t", (unit + sep) * n_trace))
    return row(*parts)


def seq_row(text, trace_repeat=1):
    return row(("m", text))


def page(content):
    return f'<div class="page">{content}</div>'


# ---------------- reference page ----------------
LOWER = list("abcdefghijklmnopqrstuvwxyz")
UPPER = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITS = list("0123456789")


def chunk(seq, n):
    return [seq[i : i + n] for i in range(0, len(seq), n)]


def ref_page():
    out = [header("Schreibvorlage", "Referenzblatt zum Laminieren")]
    out.append("<div class='sec'>Kleinbuchstaben</div>")
    for c in chunk(LOWER, 9):
        out.append(row(("m", "  ".join(c))))
    out.append(row(("m", "ä  ö  ü  ß")))
    out.append("<div class='sec'>Großbuchstaben</div>")
    for c in chunk(UPPER, 9):
        out.append(row(("m", "  ".join(c))))
    out.append(row(("m", "Ä  Ö  Ü")))
    out.append("<div class='sec'>Zahlen</div>")
    out.append(row(("m", "0   1   2   3   4   5   6   7   8   9")))
    out.append(row(("m", "10  20  30  40  50  100  1000")))
    return page("".join(out))


# ---------------- practice pages ----------------
def letters_page(title, sub, letters, n_trace=4):
    out = [header(title, sub)]
    for l in letters:
        out.append(practice_row(l, "  ", n_trace=n_trace))
    return page("".join(out))


def triple(t):
    wide = "  ".join(t.split(" ")) if t.count(" ") < 3 or t[0].isdigit() else t
    return row(("m", wide)) + row(("t", wide)) + row()


def many_pages(title, sub, items, per=5):
    return "".join(
        page(header(title, sub) + "".join(triple(t) for t in items[i : i + per]))
        for i in range(0, len(items), per)
    )


def digits_pages():
    out = [header("Zahlen üben", "Ziffern 0–9, jede einzeln")]
    for d in DIGITS:
        out.append(practice_row(d, "  ", n_trace=4))
    p1 = page("".join(out))
    p2 = many_pages("Zahlen üben", "Zahlenreihen", [
        "0 1 2 3 4 5 6 7 8 9", "9 8 7 6 5 4 3 2 1 0",
        "10 20 30 40 50 60 70 80 90", "100 250 1000 2026",
        "11 12 13 14 15 16 17 18 19",
    ])
    p3 = many_pages("Zahlen üben", "Rechnungen, Preise, Datum", [
        "3 + 4 = 7    8 − 5 = 3", "6 · 7 = 42    56 : 8 = 7",
        "12 + 29 = 41    73 − 18 = 55", "15,50 €    3,75 €    0,99 €",
        "Berlin, den 30.12.2026", "Tel. 030 1234 5678",
        "Es ist 7:45 Uhr.", "Seite 12 bis 19", "5. Klasse    1. Platz",
    ], per=5)
    return p1 + p2 + p3


def words_page():
    return many_pages("Wörter und Sätze", "Verbindungen üben", [
        "Sonne Mond Sterne", "Wasser Wiese Wolke", "Schule Freunde Pause",
        "Äpfel Öl Übung Straße", "Berlin Spree Brandenburg",
        "Der Hund läuft schnell.", "Heute scheint die Sonne.",
        "Ich schreibe schön und ordentlich.",
    ], per=5)


def build_all():
    ref = HTML(string=f"<html><head><style>{CSS}</style></head><body>{ref_page()}</body></html>")
    ref.write_pdf(f"/home/app/out/Referenzblatt_{STYLE}.pdf")

    pages = [
        letters_page("Kleinbuchstaben üben", "a – m", LOWER[:13]),
        letters_page("Kleinbuchstaben üben", "n – z", LOWER[13:]),
        letters_page("Umlaute und ß", "ä ö ü ß · Ä Ö Ü", list("äöüß") + list("ÄÖÜ")),
        letters_page("Großbuchstaben üben", "A – M", UPPER[:13]),
        letters_page("Großbuchstaben üben", "N – Z", UPPER[13:]),
        digits_pages(),
        words_page(),
    ]
    HTML(
        string=f"<html><head><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
    ).write_pdf(f"/home/app/out/Uebungsblaetter_{STYLE}.pdf")
    print("x-height ratio", xh, "font-size mm", FS)


build_all()
