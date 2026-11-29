#!/usr/bin/env python3
"""כלי משותפים לדפי העבודה: ציר מספרים (עם חיצים ושברים), מערכת צירים בארבעה רביעים,
עיצוב מספרים מכוונים בסגנון הספר, ובנייה של HTML ל-PDF.

מיובא על ידי build_ws02b.py, build_ws03.py, build_ws04.py (ומשתמש בעיצוב של build_ws01.py).
"""
import itertools
import pathlib
import subprocess
import sys
from fractions import Fraction as F

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_ws01 as w1  # noqa: E402

M = "−"                       # סימן מינוס אמיתי
BLUE, RED, GREEN, INK = "#1f4fbf", "#c0392b", "#1e8449", "#111"
FONT = w1.FONT
ROOT, OUT, SRC = w1.ROOT, w1.OUT, w1.SRC
SUB = w1.SUB
NAMELINE = w1.NAMELINE
HEB = ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב", "יג", "יד", "טו", "טז", "יז", "יח", "יט", "כ"]

w1.CSS += """
.grid2, .grid3, .grid4 { display: grid; gap: 7px 18px; margin: 4px 0 2px; }
.grid2 { grid-template-columns: repeat(2, 1fr); }
.grid3 { grid-template-columns: repeat(3, 1fr); }
.grid4 { grid-template-columns: repeat(4, 1fr); }
.it { white-space: nowrap; }
.box { display: inline-block; width: 24px; height: 20px; border: 1.5px solid #1f3a8a; background: #fff;
       vertical-align: middle; margin: 0 4px; border-radius: 2px; }
.fr { display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle;
      line-height: 1.05; font-size: .82em; margin: 0 1px; }
.fr i { font-style: normal; border-bottom: 1.2px solid #111; padding: 0 2px; }
.fr b { font-weight: normal; padding: 0 2px; }
.grey { color: #666; font-size: 9.5pt; font-weight: normal; }
.lines { display: flex; flex-direction: column; gap: 2px; margin: 4px 0; }
.lines .fig { display: flex; align-items: center; gap: 8px; text-align: right; }
.lines .fig .cap { margin: 0; min-width: 22px; }
.ans li { margin: 5px 0; }
.ans ol { list-style: none; padding: 0; margin: 4px 0; }
.blank { display: inline-block; min-width: 42px; border-bottom: 1.4px solid #111; margin: 0 3px; height: 1em; }
table.tbl td.l { text-align: right; }
"""


# ---------------------------------------------------------------- מספרים
def fr(v):
    return v if isinstance(v, F) else F(v).limit_denominator(1000)


def _dec(a):
    return f"{float(a):.6f}".rstrip("0").rstrip(".")


def frac_html(n, d):
    return f'<span class="fr"><i>{n}</i><b>{d}</b></span>'


def txt(v, mode="int", paren=True, plus=True):
    """מספר מכוון כ-HTML (לשימוש בתוך .ltr). mode: int | dec | frac.
    paren=True נותן (+3) / (−5); 0 תמיד בלי סימן ובלי סוגריים."""
    v = fr(v)
    if v == 0:
        return "0"
    s = ("+" if plus else "") if v > 0 else M
    a = abs(v)
    if a.denominator == 1:
        body = str(a.numerator)
    elif mode == "dec":
        body = _dec(a)
    else:
        whole = a.numerator // a.denominator
        rem = a - whole
        body = (str(whole) if whole else "") + frac_html(rem.numerator, rem.denominator)
    out = s + body
    return f"({out})" if paren else out


def L(s):
    return w1.L(s)


def addexp(a, b, ma="int", mb=None, eq=True, op="+"):
    mb = mb or ma
    return L(txt(a, ma) + op + txt(b, mb) + ("=" if eq else ""))


def blank_box():
    return '<span class="box"></span>'


def parts(items, start=0):
    return "".join(f'<div class="p"><b>{HEB[start + i]}.</b> {t}</div>' for i, t in enumerate(items))


def grid(items, cols=3, start=0, numbered=True):
    out = [f'<div class="grid{cols}">']
    for i, t in enumerate(items):
        lab = f"<b>{HEB[start + i]}.</b> " if numbered else ""
        out.append(f'<div class="it">{lab}{t}</div>')
    out.append("</div>")
    return "".join(out)


# ---------------------------------------------------------------- SVG: טקסט של מספר
def _svg_text(x, y, s, size, col, anchor="middle", bold=True):
    wgt = ' font-weight="bold"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"{wgt} fill="{col}">{s}</text>'


def svg_num(x, y, v, mode="int", size=13, color=None, plus=True):
    """מספר מכוון (כולל שבר מעורב) ממורכז סביב x; y הוא קו הבסיס."""
    v = fr(v)
    col = color or (RED if v < 0 else BLUE if v > 0 else INK)
    if v == 0:
        return _svg_text(x, y, "0", size, INK)
    s = ("+" if plus else "") if v > 0 else M
    a = abs(v)
    if a.denominator == 1:
        return _svg_text(x, y, s + str(a.numerator), size, col)
    if mode == "dec":
        return _svg_text(x, y, s + _dec(a), size, col)
    whole = a.numerator // a.denominator
    rem = a - whole
    cw, fs = size * 0.62, size * 0.86
    nw = max(len(str(rem.numerator)), len(str(rem.denominator))) * fs * 0.6 + 3
    lead = s + (str(whole) if whole else "")
    lw = len(lead) * cw
    x0 = x - (lw + nw) / 2
    mid = y - size * 0.32
    o = [_svg_text(x0, y, lead, size, col, anchor="start")]
    cx = x0 + lw + nw / 2
    o.append(_svg_text(cx, mid - 2, rem.numerator, fs, col))
    o.append(f'<line x1="{cx - nw / 2:.1f}" y1="{mid:.1f}" x2="{cx + nw / 2:.1f}" y2="{mid:.1f}" '
             f'stroke="{col}" stroke-width="1.3"/>')
    o.append(_svg_text(cx, mid + fs * 0.85, rem.denominator, fs, col))
    return "".join(o)


# ---------------------------------------------------------------- SVG: ציר מספרים
_ids = itertools.count(1)


def numline(lo, hi, step=1, labeled=None, boxes=(), points=(), arrows=(), cell=46, mode="int",
            ticks=True, show_zero=False, w=None, size=13, pname="above", tick_at=()):
    """ציר מספרים אופקי.
    cell: פיקסלים ליחידה אחת; step: מרחק בין שנתות.
    labeled: ערכים לתיוג (ברירת מחדל: השלמים); boxes: שנתות עם מסגרת ריקה להשלמה.
    points: [(ערך, שם)]; arrows: [(מ, עד, טקסט)] - קשת-חץ מעל הציר.
    ticks=False: רק נקודות וה-0 (לצירים שבהם המיקום "בערך", בלי קנה מידה)."""
    lo, hi, step = fr(lo), fr(hi), fr(step)
    n = int((hi - lo) / step)
    Lm, Rm = 30, 40
    Tm = 40 + (50 if arrows else 0)
    H = Tm + 56
    W = int(Lm + float(hi - lo) * cell + Rm)
    X = lambda v: Lm + float(fr(v) - lo) * cell
    y0 = Tm
    mk = next(_ids)
    lab = None if labeled is None else {fr(v) for v in labeled}
    bx = {fr(v) for v in boxes}
    tick_set = {fr(v) for v in tick_at}
    size_css = f"width:{w}px;height:auto;" if w else ""
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr;{size_css}" {FONT}>']
    o.append(f'<defs><marker id="m{mk}b" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">'
             f'<path d="M0,0 L9,4.5 L0,9 z" fill="{BLUE}"/></marker>'
             f'<marker id="m{mk}r" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">'
             f'<path d="M0,0 L9,4.5 L0,9 z" fill="{RED}"/></marker></defs>')
    xe = X(hi) + 22
    o.append(f'<line x1="{X(lo) - 14:.1f}" y1="{y0}" x2="{xe:.1f}" y2="{y0}" stroke="#2e7d32" stroke-width="2.2"/>')
    o.append(f'<polygon points="{xe + 8:.1f},{y0} {xe - 3:.1f},{y0 - 5} {xe - 3:.1f},{y0 + 5}" fill="#2e7d32"/>')
    for i in range(n + 1):
        v = lo + i * step
        if ticks or (show_zero and v == 0) or v in tick_set:
            tl = 8 if v == 0 else 6
            o.append(f'<line x1="{X(v):.1f}" y1="{y0 - tl}" x2="{X(v):.1f}" y2="{y0 + tl}" '
                     f'stroke="#2e7d32" stroke-width="2"/>')
        show = (v in lab) if lab is not None else (ticks and v.denominator == 1)
        if show or (show_zero and v == 0):
            o.append(svg_num(X(v), y0 + 26, v, mode, size))
        if v in bx:
            o.append(f'<rect x="{X(v) - 17:.1f}" y="{y0 + 11}" width="34" height="26" rx="2" fill="#fff" '
                     f'stroke="#1f3a8a" stroke-width="1.7"/>')
    for a, b, t in arrows:
        xa, xb = X(a), X(b)
        right = fr(b) > fr(a)
        col, mkr = (BLUE, "b") if right else (RED, "r")
        h = 34
        o.append(f'<circle cx="{xa:.1f}" cy="{y0 - 8}" r="3" fill="{col}"/>')
        o.append(f'<path d="M{xa:.1f},{y0 - 8} Q{(xa + xb) / 2:.1f},{y0 - 8 - 2 * h} {xb:.1f},{y0 - 11}" fill="none" '
                 f'stroke="{col}" stroke-width="2.3" marker-end="url(#m{mk}{mkr})"/>')
        if t:
            o.append(_svg_text((xa + xb) / 2, y0 - 8 - h - 6, t, 13.5, col))
    for v, name in points:
        o.append(f'<circle cx="{X(v):.1f}" cy="{y0}" r="5.6" fill="{RED}"/>')
        ny = y0 - 14 if pname == "above" else y0 + 50
        o.append(_svg_text(X(v), ny, name, 14.5, INK))
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- SVG: מערכת צירים בארבעה רביעים
def _cs(v):
    v = fr(v)
    s = M if v < 0 else ""
    a = abs(v)
    return s + (str(a.numerator) if a.denominator == 1 else _dec(a))


def plane4(xmin, xmax, ymin, ymax, cell=26, xunit=1, yunit=1, xlab=1, ylab=1,
           pts=(), polys=(), segs=(), quad=False, w=None, grid_on=True):
    """מערכת צירים שהצירים בה עוברים דרך ראשית הצירים. הקואורדינטות בערכים אמיתיים.
    pts: dict(x, y, name, color, kind=fill|hollow|dot, dx, dy, coords)
    polys: [(נקודות, מילוי, קו)]; segs: [((x1,y1),(x2,y2), צבע)]."""
    xmin, xmax, ymin, ymax, xunit, yunit = map(fr, (xmin, xmax, ymin, ymax, xunit, yunit))
    Lm, Rm, Tm, Bm = 42, 36, 36, 34
    nx, ny = (xmax - xmin) / xunit, (ymax - ymin) / yunit
    W, H = int(Lm + float(nx) * cell + Rm), int(Tm + float(ny) * cell + Bm)
    X = lambda v: Lm + float((fr(v) - xmin) / xunit) * cell
    Y = lambda v: Tm + float((ymax - fr(v)) / yunit) * cell
    x0, y0 = X(0), Y(0)
    size_css = f"width:{w}px;height:auto;" if w else ""
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr;{size_css}" {FONT}>']
    if grid_on:
        v = xmin
        while v <= xmax:
            o.append(f'<line x1="{X(v):.1f}" y1="{Y(ymin):.1f}" x2="{X(v):.1f}" y2="{Y(ymax):.1f}" stroke="#d4d4d4"/>')
            v += xunit
        v = ymin
        while v <= ymax:
            o.append(f'<line x1="{X(xmin):.1f}" y1="{Y(v):.1f}" x2="{X(xmax):.1f}" y2="{Y(v):.1f}" stroke="#d4d4d4"/>')
            v += yunit
    if quad:
        for lab, qx, qy in (("I", X(xmax) - 16, Y(ymax) + 20), ("II", X(xmin) + 18, Y(ymax) + 20),
                            ("III", X(xmin) + 20, Y(ymin) - 8), ("IV", X(xmax) - 18, Y(ymin) - 8)):
            o.append(_svg_text(qx, qy, lab, 17, "#b9c0d4"))
    for pl, fill, stroke in polys:
        o.append(f'<polygon points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pl)}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="2.2"/>')
    for (a, b), (c, d), col in segs:
        o.append(f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="{col}" '
                 f'stroke-width="3"/>')
    ax, ay = X(xmax) + 16, Y(ymax) - 16
    o.append(f'<line x1="{X(xmin) - 6:.1f}" y1="{y0:.1f}" x2="{ax:.1f}" y2="{y0:.1f}" stroke="#111" stroke-width="1.7"/>')
    o.append(f'<line x1="{x0:.1f}" y1="{Y(ymin) + 6:.1f}" x2="{x0:.1f}" y2="{ay:.1f}" stroke="#111" stroke-width="1.7"/>')
    o.append(f'<polygon points="{ax + 7:.1f},{y0:.1f} {ax - 3:.1f},{y0 - 4:.1f} {ax - 3:.1f},{y0 + 4:.1f}" fill="#111"/>')
    o.append(f'<polygon points="{x0:.1f},{ay - 7:.1f} {x0 - 4:.1f},{ay + 3:.1f} {x0 + 4:.1f},{ay + 3:.1f}" fill="#111"/>')
    o.append(_svg_text(ax + 12, y0 + 16, "x", 13, INK, bold=False).replace("<text", '<text font-style="italic"'))
    o.append(_svg_text(x0 + 13, ay - 2, "y", 13, INK, bold=False).replace("<text", '<text font-style="italic"'))
    v, i = xmin, 0
    while v <= xmax:
        if v != 0 and i % xlab == 0 and (int(v / xunit) % xlab == 0):
            o.append(f'<line x1="{X(v):.1f}" y1="{y0 - 3:.1f}" x2="{X(v):.1f}" y2="{y0 + 3:.1f}" stroke="#111"/>')
            o.append(_svg_text(X(v), y0 + 15, _cs(v), 10.5, INK, bold=False))
        v += xunit
        i += 1
    v, i = ymin, 0
    while v <= ymax:
        if v != 0 and (int(v / yunit) % ylab == 0):
            o.append(f'<line x1="{x0 - 3:.1f}" y1="{Y(v):.1f}" x2="{x0 + 3:.1f}" y2="{Y(v):.1f}" stroke="#111"/>')
            o.append(_svg_text(x0 - 7, Y(v) + 3.5, _cs(v), 10.5, INK, anchor="end", bold=False))
        v += yunit
        i += 1
    o.append(_svg_text(x0 - 8, y0 + 15, "0", 10.5, INK, anchor="end", bold=False))
    for p in pts:
        px, py = X(p["x"]), Y(p["y"])
        kind, col = p.get("kind", "fill"), p.get("color", BLUE)
        if kind == "hollow":
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#fff" stroke="{col}" stroke-width="2"/>')
        else:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{3.2 if kind == "dot" else 4.6}" '
                     f'fill="{INK if kind == "dot" else col}"/>')
        name = p.get("name", "")
        if p.get("coords"):
            name = f'{name} ({_cs(p["x"])}, {_cs(p["y"])})'.strip()
        if name:
            o.append(_svg_text(px + p.get("dx", 7), py + p.get("dy", -7), name, 12.5, INK,
                               anchor=p.get("anchor", "start")))
    o.append("</svg>")
    return "".join(o)


def fig(svg, cap=""):
    return w1.fig(svg, cap)


def build(name, html):
    SRC.mkdir(parents=True, exist_ok=True)
    (SRC / f"{name}.html").write_text(html, encoding="utf-8")
    subprocess.run(["node", str(ROOT / "tools" / "html2pdf.js"), str(SRC / f"{name}.html"),
                    str(OUT / f"{name}.pdf")], check=True)
    print("built", OUT / f"{name}.pdf")
