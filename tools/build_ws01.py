#!/usr/bin/env python3
"""בונה את דפי העבודה של נושא 1 (מערכת צירים וגרפים, עמ' 26-34) ל-HTML ול-PDF.

שימוש:  python3 tools/build_ws01.py
פלט:    worksheets/01a-areas.pdf, worksheets/01b-graphs.pdf, worksheets/01-answers.pdf
        (וקבצי ה-HTML המקוריים בתיקיית worksheets/src, לעריכה)
"""
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "worksheets"
SRC = OUT / "src"

# ---------------------------------------------------------------- נתונים
DAYS = ["א׳", "ב׳", "ג׳", "ד׳", "ה׳"]
BOOKS = [15, 20, 10, 25, 20]            # תרגיל 6: ספרים שהושאלו
MINUTES = [20, 35, 15, 40, 30]          # תרגיל 7: דקות קריאה
BAGS = {10: 60, 15: 80, 20: 100, 25: 100, 30: 140}   # תרגיל 8: נפח -> מחיר
PARK = {2019: 38, 2020: 40, 2021: 40, 2022: 42, 2023: 44, 2024: 44, 2025: 44, 2026: 46}
ART = [12, 8, 16, 10, 6]                # תרגיל 10: חוג ציור
MUSIC = [10, 14, 9, 11, 11]             # תרגיל 10: חוג מוזיקה

# ---------------------------------------------------------------- בדיקות נכונות לתשובות
assert (5 - 2) * 4 // 4 == 3                                   # תרג' 1א: צלע 3
assert 3 * 4 == 12 and 3 * 3 == 9
assert 2 * (3 + 5) == 16 and 3 * 5 == 15                       # תרג' 1ב
assert (8 - 2) * (4 - 1) == 18                                 # תרג' 2
assert (6 - 2) * (20 // 4 + 1 - 1) == 20 and 1 + 20 // (6 - 2) == 6   # תרג' 3א
assert 1 + 15 // (7 - 2) == 4 and (7 - 2) * (4 - 1) == 15      # תרג' 3ב
assert 4 + 14 // (3 - 1) == 11 and (11 - 4) * (3 - 1) == 14    # תרג' 3ג
assert 3 * 4 * 4 == 48                                          # תרג' 4
assert [n for n in range(1, 10) if 10 < n * n < 30] == [4, 5]   # תרג' 5
assert BOOKS.index(max(BOOKS)) == 3 and BOOKS.index(min(BOOKS)) == 2 and BOOKS[2] * 2 == 20
assert [d for d, m in zip(DAYS, MINUTES) if not 20 <= m <= 35] == ["ג׳", "ד׳"]
ex7c = [25, 30, 35, 20, 28]
assert all(20 <= m <= 35 for m in ex7c) and ex7c[2] > max(ex7c[:2] + ex7c[3:])
assert BAGS[15] == 80
inc = sorted(BAGS)
assert not all(BAGS[a] < BAGS[b] for a, b in zip(inc, inc[1:]))           # יעל טועה
ok = [k for k in inc if (lambda r: all(BAGS[a] < BAGS[b] for a, b in zip(r, r[1:])))([x for x in inc if x != k])]
assert ok == [20, 25]
assert [v - 20 for v in BAGS.values()] == [40, 60, 80, 80, 120]
assert PARK[2022] == 42 and PARK[2026] - PARK[2019] == 8
assert [y for y in (2023, 2024, 2025)] and PARK[2023] == PARK[2024] == PARK[2025]
assert sum(ART) == 52 and [d for d, a, m in zip(DAYS, ART, MUSIC) if a > m] == ["א׳", "ג׳"]
diffs = [abs(a - m) for a, m in zip(ART, MUSIC)]
assert diffs.index(max(diffs)) == 2 and max(diffs) == 7 and MUSIC.index(max(MUSIC)) == 1

# ---------------------------------------------------------------- SVG
BLUE, RED, GREEN = "#1f4fbf", "#c0392b", "#1e8449"
FONT = "font-family=\"Liberation Sans, DejaVu Sans, sans-serif\""


def plane(xmin, xmax, ymin, ymax, cx, cy, xticks, yticks, xlabels=None,
          polys=(), pts=(), ytitle="", xtitle="", zero=False, w=None):
    """מערכת צירים: ציר x אופקי (גדל ימינה), ציר y אנכי. כל הקואורדינטות בערכי הנתונים.
    w: רוחב תצוגה בפיקסלים (אופציונלי; הגובה נגזר אוטומטית)."""
    Lm, Rm, Tm, Bm = 46, 40, 46, 40
    W = Lm + (xmax - xmin) * cx + Rm
    H = Tm + (ymax - ymin) * cy + Bm
    X = lambda x: Lm + (x - xmin) * cx
    Y = lambda y: Tm + (ymax - y) * cy
    size = f"width:{w}px;height:auto;" if w else ""
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr;{size}" {FONT}>']
    for x in xticks:
        o.append(f'<line x1="{X(x)}" y1="{Y(ymin)}" x2="{X(x)}" y2="{Y(ymax)}" stroke="#d4d4d4" stroke-width="1"/>')
    for y in yticks:
        o.append(f'<line x1="{X(xmin)}" y1="{Y(y)}" x2="{X(xmax)}" y2="{Y(y)}" stroke="#d4d4d4" stroke-width="1"/>')
    for pts_, fill, stroke in polys:
        s = " ".join(f"{X(a)},{Y(b)}" for a, b in pts_)
        o.append(f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>')
    # צירים + ראשי חץ
    ax, ay = X(xmax) + 14, Y(ymax) - 14
    o.append(f'<line x1="{X(xmin)}" y1="{Y(ymin)}" x2="{ax}" y2="{Y(ymin)}" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<line x1="{X(xmin)}" y1="{Y(ymin)}" x2="{X(xmin)}" y2="{ay}" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<polygon points="{ax+6},{Y(ymin)} {ax-3},{Y(ymin)-4} {ax-3},{Y(ymin)+4}" fill="#111"/>')
    o.append(f'<polygon points="{X(xmin)},{ay-6} {X(xmin)-4},{ay+3} {X(xmin)+4},{ay+3}" fill="#111"/>')
    for x in xticks:
        o.append(f'<line x1="{X(x)}" y1="{Y(ymin)-3}" x2="{X(x)}" y2="{Y(ymin)+3}" stroke="#111"/>')
        if zero and x == 0:
            continue
        lab = (xlabels or {}).get(x, str(x))
        o.append(f'<text x="{X(x)}" y="{Y(ymin)+17}" text-anchor="middle" font-size="11">{lab}</text>')
    for y in yticks:
        o.append(f'<line x1="{X(xmin)-3}" y1="{Y(y)}" x2="{X(xmin)+3}" y2="{Y(y)}" stroke="#111"/>')
        if zero and y == 0:
            continue
        o.append(f'<text x="{X(xmin)-8}" y="{Y(y)+4}" text-anchor="end" font-size="11">{y}</text>')
    if zero:
        o.append(f'<text x="{X(0)-8}" y="{Y(0)+17}" text-anchor="end" font-size="11">0</text>')
    o.append(f'<text x="{X(xmax)+22}" y="{Y(ymin)+4}" font-size="13" font-style="italic">x</text>')
    o.append(f'<text x="{X(xmin)-14}" y="{ay-2}" font-size="13" font-style="italic">y</text>')
    if ytitle:
        o.append(f'<text x="2" y="13" font-size="11.5" font-weight="bold">{ytitle}</text>')
    if xtitle:
        o.append(f'<text x="{W-2}" y="{H-5}" text-anchor="end" font-size="11.5" font-weight="bold">{xtitle}</text>')
    for p in pts:
        px, py = X(p["x"]), Y(p["y"])
        kind, col = p.get("kind", "fill"), p.get("color", BLUE)
        if kind == "fill":
            o.append(f'<circle cx="{px}" cy="{py}" r="4.6" fill="{col}"/>')
        elif kind == "hollow":
            o.append(f'<circle cx="{px}" cy="{py}" r="5.4" fill="#fff" stroke="{col}" stroke-width="2"/>')
        elif kind == "dot":
            o.append(f'<circle cx="{px}" cy="{py}" r="3.2" fill="#111"/>')
        if p.get("label"):
            o.append(f'<text x="{px+p.get("dx", 7)}" y="{py+p.get("dy", -7)}" font-size="12" '
                     f'font-weight="bold" text-anchor="{p.get("anchor", "start")}">{p["label"]}</text>')
    o.append("</svg>")
    return "".join(o)


def rect_fig(bl, br, tl, tr, w=205):
    """מלבן סכמטי (לא בקנה מידה) עם ארבע תוויות קודקודים, מעל צירים.
    התוויות הן טקסט רגיל (לא HTML) כי הן בתוך SVG."""
    W, H = 250, 158
    ox, oy = 28, 140
    l, r, t, b = 78, 198, 52, 104
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr;width:{w}px;height:auto" {FONT}>']
    o.append(f'<line x1="{ox}" y1="{oy}" x2="{W-8}" y2="{oy}" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="8" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<polygon points="{W-2},{oy} {W-11},{oy-4} {W-11},{oy+4}" fill="#111"/>')
    o.append(f'<polygon points="{ox},2 {ox-4},11 {ox+4},11" fill="#111"/>')
    o.append(f'<text x="{W-6}" y="{oy-6}" text-anchor="end" font-size="13" font-style="italic">x</text>')
    o.append(f'<text x="{ox+9}" y="14" font-size="13" font-style="italic">y</text>')
    o.append(f'<rect x="{l}" y="{t}" width="{r-l}" height="{b-t}" fill="#fff3b0" stroke="#b58900" stroke-width="2.2"/>')
    for (cx_, cy_) in ((l, t), (r, t), (l, b), (r, b)):
        o.append(f'<circle cx="{cx_}" cy="{cy_}" r="3.2" fill="#111"/>')
    o.append(f'<text x="{l}" y="{t-8}" text-anchor="middle" font-size="12.5">{tl}</text>')
    o.append(f'<text x="{r}" y="{t-8}" text-anchor="middle" font-size="12.5">{tr}</text>')
    o.append(f'<text x="{l}" y="{b+18}" text-anchor="middle" font-size="12.5">{bl}</text>')
    o.append(f'<text x="{r}" y="{b+18}" text-anchor="middle" font-size="12.5">{br}</text>')
    o.append("</svg>")
    return "".join(o)


def lshape():
    """צורה של שלושה ריבועים זהים (בסיס שני ריבועים + ריבוע מעליהם משמאל), צמודה לצירים."""
    W, H = 262, 176
    ox, oy, s = 38, 152, 50
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr" {FONT}>']
    sq = [(ox, oy - s), (ox + s, oy - s), (ox, oy - 2 * s)]
    for (x, y) in sq:
        o.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fff3b0" stroke="#b58900" stroke-width="2.2"/>')
    o.append(f'<line x1="{ox}" y1="{oy}" x2="{W-8}" y2="{oy}" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="10" stroke="#111" stroke-width="1.6"/>')
    o.append(f'<polygon points="{W-2},{oy} {W-11},{oy-4} {W-11},{oy+4}" fill="#111"/>')
    o.append(f'<polygon points="{ox},4 {ox-4},13 {ox+4},13" fill="#111"/>')
    o.append(f'<text x="{W-6}" y="{oy-6}" text-anchor="end" font-size="13" font-style="italic">x</text>')
    o.append(f'<text x="{ox-14}" y="16" font-size="13" font-style="italic">y</text>')
    o.append(f'<text x="{ox-8}" y="{oy+16}" text-anchor="end" font-size="11">0</text>')
    for (x, y, lab, dx, dy, anc) in (
        (ox + 2 * s, oy - s, "A(8, 4)", 8, 4, "start"),
        (ox + s, oy - 2 * s, "B", 7, -6, "start"),
        (ox + s, oy, "C", 0, 17, "middle"),
    ):
        o.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#111"/>')
        o.append(f'<text x="{x+dx}" y="{y+dy}" font-size="12.5" font-weight="bold" text-anchor="{anc}">{lab}</text>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- HTML
CSS = """
@page { size: A4; margin: 13mm 14mm 17mm; }
* { box-sizing: border-box; }
html { direction: rtl; }
body { margin: 0; font-family: "Liberation Sans", "DejaVu Sans", sans-serif; font-size: 11.5pt;
       line-height: 1.5; color: #111; text-align: right; }
.ltr { direction: ltr; unicode-bidi: isolate; }
.topics { display: flex; flex-wrap: wrap; gap: 4px 6px; align-items: center; margin: 0 0 6px; font-size: 8.6pt; }
.topics .tl { color: #555; margin-left: 4px; }
.chip { border: 1px solid #b8c4e0; border-radius: 10px; padding: 1px 8px; color: #6b7280; background: #f8fafc; }
.chip.on { background: #1f3a8a; color: #fff; border-color: #1f3a8a; }
.runfoot { position: fixed; bottom: -11mm; left: 0; right: 0; text-align: center; font-size: 8.5pt; color: #1f3a8a;
           border-top: 1px solid #c7d2ea; padding-top: 2px; }
header { background: #1f3a8a; color: #fff; padding: 9px 14px; border-radius: 6px; margin-bottom: 8px; }
header h1 { font-size: 17pt; margin: 0; }
header .sub { font-size: 9.5pt; opacity: .92; margin-top: 2px; }
.nameline { display: flex; justify-content: space-between; margin: 6px 2px 8px; font-size: 10.5pt; }
.note { background: #eef3fb; border-right: 4px solid #1f3a8a; padding: 6px 10px; margin: 0 0 10px;
        font-size: 10.5pt; border-radius: 3px; }
.note p { margin: 2px 0; }
h2 { break-after: avoid; font-size: 13pt; color: #1f3a8a; margin: 12px 0 6px; border-bottom: 1.5px solid #1f3a8a; padding-bottom: 2px; }
.ex { display: flex; gap: 9px; margin: 0 0 13px; break-inside: avoid; }
.numcol { flex: none; width: 36px; text-align: center; }
.lvl { font-size: 7.5pt; line-height: 1.15; font-weight: bold; margin-top: 2px; }
.num { margin: 1px auto 0; width: 25px; height: 25px; border-radius: 50%; background: #1f3a8a; color: #fff;
       text-align: center; line-height: 25px; font-weight: bold; font-size: 11pt; }
.num.star { background: #b45309; }
.body { flex: 1; min-width: 0; }
.lead { margin: 0 0 4px; }
.p { margin: 3px 0; }
.row { display: flex; gap: 14px; align-items: flex-start; flex-wrap: wrap; }
.row .q { flex: 1 1 250px; min-width: 0; }
.figs { display: flex; gap: 16px; flex-wrap: wrap; align-items: flex-end; margin: 4px 0; }
.fig { text-align: center; font-size: 10pt; break-inside: avoid; }
.fig .cap { margin-top: 1px; font-weight: bold; }
svg.plane { max-width: 100%; height: auto; }
table.tbl { border-collapse: collapse; margin: 4px 0 6px; }
table.tbl th, table.tbl td { border: 1.2px solid #1f3a8a; padding: 3px 11px; text-align: center; }
table.tbl th { background: #dbe6fb; }
.legend { font-size: 10.5pt; margin: 2px 0 2px; }
.ans li { margin: 5px 0; }
.ans ol { list-style: none; padding: 0; margin: 4px 0; }
.small { font-size: 9.5pt; color: #444; }
"""

HE = "אבגדהוזחטי"


def L(s):
    return f'<span class="ltr">{s}</span>'


def parts(items, start=0):
    return "".join(f'<div class="p"><b>{HE[start+i]}.</b> {t}</div>' for i, t in enumerate(items))


LEVELS = {}          # מספר תרגיל -> 1/2/3; כל בונה דף קובע אותו לפני הבנייה
LV = {1: ("★", "בסיס", "#2e7d32"), 2: ("★★", "בינוני", "#b45309"), 3: ("★★★", "אתגר", "#b91c1c")}
LEGEND = ('<div class="legend"><b>רמות קושי:</b> '
          '<span style="color:#2e7d32">★ בסיס</span> — חובה לדעת; '
          '<span style="color:#b45309">★★ בינוני</span> — כמה שלבים; '
          '<span style="color:#b91c1c">★★★ אתגר</span> — הסבר, דוגמה נגדית או כמה תנאים. '
          'מתחילים מ-★ ורק אחר כך עוברים הלאה.</div>')


def ex(n, lead, body, star=False, level=None):
    level = level or LEVELS.get(n)
    cls = "num star" if star else "num"
    num = f"{n}" + ("*" if star else "")
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    badge = ""
    if level:
        stars, name, col = LV[level]
        badge = f'<div class="lvl" style="color:{col}">{stars}<br>{name}</div>'
    return (f'<section class="ex"><div class="numcol"><div class="{cls}">{num}</div>{badge}</div>'
            f'<div class="body">{lead_html}{body}</div></section>')


def fig(svg, cap=""):
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<div class="fig">{svg}{c}</div>'


TOPICS = {1: ("מערכת צירים וגרפים", "עמ׳ 26–34"), 2: ("מספרים מכוונים וציר המספרים", "עמ׳ 39–58"),
          3: ("חיבור מספרים מכוונים", "עמ׳ 62–82"), 4: ("הרחבת מערכת הצירים", "עמ׳ 102–109"),
          5: ("זוויות", "עמ׳ 185–251")}
CUR_TOPIC = []      # מספרי הנושאים של הדף הנוכחי; כל בונה קובע לפני הבנייה


def topic_strip(cur):
    chips = "".join(
        f'<span class="chip{" on" if n in cur else ""}"><b>נושא {n}</b> · {t}</span>' for n, (t, _) in TOPICS.items())
    return f'<div class="topics"><span class="tl">חמשת הנושאים למבחן:</span>{chips}</div>'


def topic_footer(cur):
    if not cur:
        return ""
    t = " + ".join(f"נושא {n}: {TOPICS[n][0]} ({TOPICS[n][1]})" for n in cur)
    return f'<meta name="runfoot" content="את פותרת עכשיו: {t}">'


def page(title, sub, inner, topics=None):
    cur = list(CUR_TOPIC if topics is None else topics)
    strip = topic_strip(cur) if cur else ""
    return (f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{title}</title>'
            f'{topic_footer(cur)}<style>{CSS}</style></head><body>'
            f'<header><h1>{title}</h1><div class="sub">{sub}</div></header>{strip}{inner}</body></html>')


NAMELINE = '<div class="nameline"><span>שם: ______________________</span><span>תאריך: ______________</span></div>'
SUB = "הכנה למבחן במתמטיקה · כיתה ז׳ · ספר: בכיוון הנכון עם ארכימדס, כרך א׳"

# ---------------------------------------------------------------- דף 1א
def build_a():
    LEVELS.clear()
    LEVELS.update({1: 1, 2: 2, 3: 2, 4: 2, 5: 3})
    sq = plane(0, 7, 0, 5, 26, 26, range(1, 8), range(1, 6), zero=True,
               polys=[([(2, 1), (5, 1), (5, 4), (2, 4)], "#cfe3f7", BLUE)])
    rc = plane(0, 8, 0, 6, 26, 26, range(1, 9), range(1, 7), zero=True,
               polys=[([(7, 2), (7, 5), (2, 5), (2, 2)], "#f6d5d1", RED)],
               pts=[dict(x=7, y=2, kind="dot", label="A", dx=8, dy=16),
                    dict(x=7, y=5, kind="dot", label="B", dx=8, dy=-6),
                    dict(x=2, y=5, kind="dot", label="C", dx=-14, dy=-6),
                    dict(x=2, y=2, kind="dot", label="D", dx=-15, dy=16)])
    e1 = ex(1, "בכל סעיף מופיעה צורה שצלעותיה מקבילות לצירים (כל משבצת היא יחידה אחת).",
            '<div class="figs">' + fig(sq, "א.") + fig(rc, "ב.") + "</div>" +
            parts([
                "חשבו את אורך צלע הריבוע, את היקפו ואת שטחו.",
                f"חשבו את אורך הצלע {L('AB')}, את אורך הצלע {L('BC')}, את היקף המלבן ואת שטחו.",
            ]))
    e2 = ex(2, f"במערכת צירים נתון מלבן שצלעותיו מקבילות לצירים. הנקודות {L('P(2, 1)')} ו-{L('R(8, 4)')} "
               "הן קודקודים <b>נגדיים</b> של המלבן (כלומר, אינם סמוכים).",
            parts([
                "דנה טוענת: ״אפשר למצוא את שיעורי שני הקודקודים האחרים של המלבן גם בלי נתונים נוספים״. "
                "האם דנה צודקת? אם כן — כתבו את השיעורים. אם לא — הסבירו מדוע.",
                "חשבו את שטח המלבן.",
            ]))
    f3 = ('<div class="figs">' +
          fig(rect_fig("(1, 2)", "(□, 2)", "(1, 6)", "(□, 6)"), "א. שטח החלקה: 20 מ״ר") +
          fig(rect_fig("(2, 1)", "(7, 1)", "(2, □)", "(7, □)"), "ב. שטח החלקה: 15 מ״ר") +
          fig(rect_fig("(4, 1)", "(□, 1)", "(4, 3)", "(□, 3)"), "ג. שטח החלקה: 14 מ״ר") +
          "</div>")
    e3 = ex(3, "כל אחת משלוש החלקות היא מלבן שצלעותיו מקבילות לצירים, וכל יחידה במערכת הצירים מייצגת מטר אחד. "
               "בכל חלקה נתון השטח, ובשיעורי אחד הקודקודים חסר מספר. מצאו את המספר החסר (□). "
               "<span class='small'>(השרטוטים אינם בקנה מידה)</span>", f3)
    e4 = ex(4, "בשרטוט מופיעה צורה צהובה המורכבת משלושה ריבועים <b>זהים</b> במערכת הצירים. "
               f"נתון: {L('A(8, 4)')}.",
            '<div class="row"><div class="q">' +
            parts([f"מצאו את שיעורי הנקודות {L('B')} ו-{L('C')}.", "חשבו את שטח הצורה הצהובה."]) +
            "</div>" + fig(lshape()) + "</div>")
    e5 = ex(5, f"ריבוע {L('ABCD')} צלעותיו מקבילות לצירים. הקודקוד {L('A(1, 1)')} הוא הקודקוד השמאלי-התחתון "
               f"של הריבוע, והקודקוד {L('C')} הוא הקודקוד הנגדי לו (הימני-העליון).",
            parts([f"הציעו שתי אפשרויות לשיעורי הנקודה {L('C')}, כך ששטח הריבוע יהיה גדול מ-10 וקטן מ-30. "
                   "לכל אפשרות כתבו גם את שטח הריבוע."]), star=True)
    note = (LEGEND + '<div class="note"><p><b>תזכורת:</b> שטח מלבן = אורך · רוחב; היקף מלבן = סכום ארבע הצלעות. '
            'בריבוע כל ארבע הצלעות שוות, ולכן שטח ריבוע = צלע · צלע.</p>'
            '<p>פותרים במחברת ומציגים את דרך הפתרון (גם בדוגמת המבחן של ארכימדס מבקשים להציג דרך); '
            'בשרטוטים שבדף אפשר לסמן ולכתוב ישירות.</p></div>')
    inner = (NAMELINE + note + "<h2>שטחים במערכת צירים (רביע 1) · עמ׳ 26–28</h2>" +
             e1 + e2 + e3 + e4 + e5)
    return page("דף עבודה 1א׳ — שטחים במערכת צירים", SUB + " · עמ׳ 26–28", inner)


# ---------------------------------------------------------------- דף 1ב
def days_labels():
    return {i + 1: d for i, d in enumerate(DAYS)}


def build_b():
    LEVELS.clear()
    LEVELS.update({6: 1, 7: 2, 8: 2, 9: 2, 10: 1})
    dl = days_labels()
    # 6
    g6 = plane(0, 6, 0, 30, 46, 7.5, range(1, 6), range(0, 31, 5), xlabels=dl,
               ytitle="מספר הספרים", xtitle="יום בשבוע",
               pts=[dict(x=i + 1, y=v, label="ABCDE"[i], dx=8, dy=-6) for i, v in enumerate(BOOKS)])
    e6 = ex(6, "הגרף מציג כמה ספרים הושאלו מספריית בית הספר בכל אחד מחמשת ימי הלימודים (ימים א׳–ה׳).",
            '<div class="row"><div class="q">' + parts([
                f"מה מייצג ציר ה-{L('x')}? ומה מייצג ציר ה-{L('y')}?",
                f"מהם שיעורי הנקודה {L('C')}, ומהי משמעותם?",
                "באיזה יום הושאלו הכי הרבה ספרים? באיזה יום הושאלו הכי מעט?",
                "באילו שני ימים הושאלו אותו מספר ספרים?",
                "התברר שביום ג׳ הושאלו פי 2 ספרים ממה שמופיע בגרף. איזו נקודה צריך לשנות? "
                "סמנו בגרף את מיקומה החדש.",
            ]) + "</div>" + fig(g6) + "</div>")
    # 7
    blank7 = lambda: plane(0, 6, 0, 45, 36, 5.2, range(1, 6), range(0, 46, 5), xlabels=dl,
                           ytitle="מספר דקות", xtitle="יום בשבוע")
    tbl = ('<table class="tbl"><tr><th>יום בשבוע</th>' + "".join(f"<td>{d}</td>" for d in DAYS) + "</tr>"
           '<tr><th>דקות קריאה</th>' + "".join(f"<td>{m}</td>" for m in MINUTES) + "</tr></table>")
    e7 = ex(7, "נועה רשמה כמה דקות קראה בכל אחד מימי הלימודים:",
            tbl + parts([
                "סמנו במערכת הצירים הראשונה נקודות המתארות את הנתונים שבטבלה.",
                "המורה ממליצה לקרוא לפחות 20 דקות ולא יותר מ-35 דקות ביום. באילו ימים נועה לא עמדה "
                "בהמלצה? הסבירו.",
                "בשבוע אחר קרא דן בכל אחד מהימים לפי ההמלצה של המורה, וביום ג׳ קרא יותר מאשר בכל יום אחר. "
                "סמנו במערכת הצירים השנייה חמש נקודות שמתאימות לתיאור.",
            ]) + '<div class="figs">' + fig(blank7(), "מערכת צירים לסעיף א׳") +
            fig(blank7(), "מערכת צירים לסעיף ג׳") + "</div>")
    # 8
    g8 = plane(0, 35, 0, 160, 7, 1.5, range(5, 36, 5), range(0, 161, 20), w=315,
               ytitle="מחיר בש״ח", xtitle="נפח בליטרים",
               pts=[dict(x=k, y=v) for k, v in BAGS.items()])
    b8 = plane(0, 35, 0, 160, 7, 1.5, range(5, 36, 5), range(0, 161, 20), w=315,
               ytitle="מחיר בש״ח", xtitle="נפח בליטרים")
    e8 = ex(8, "הגרף מציג את מחיר תיק בית ספר בחנות לפי נפחו בליטרים.",
            parts([
                "מה מחירו של תיק בנפח 15 ליטר?",
                "יעל טוענת: ״ככל שהתיק גדול יותר, כך מחירו גבוה יותר״. האם יעל צודקת? אם כן — הסבירו. "
                "אם לא — הצביעו על נתון בגרף שסותר את דבריה.",
                "הציעו נקודה שאם נסיר אותה מהגרף, טענתה של יעל תהיה נכונה.",
                "בחנות הודיעו על מבצע: מחיר כל תיק יורד ב-20 ש״ח. סמנו במערכת הצירים הריקה את המחירים החדשים.",
            ]) + '<div class="figs">' + fig(g8, "הגרף") + fig(b8, "מערכת צירים לסעיף ד׳") + "</div>")
    # 9
    g9 = plane(2018, 2027, 36, 48, 36, 18, range(2019, 2027), range(36, 49, 2),
               ytitle="מחיר כרטיס בש״ח", xtitle="שנה",
               pts=[dict(x=y, y=v) for y, v in PARK.items()])
    e9 = ex(9, "הגרף מציג את מחיר כרטיס הכניסה לפארק בכל אחת מהשנים 2019–2026.",
            '<div class="row"><div class="q">' + parts([
                f"גדעון אמר: ״ציר ה-{L('y')} אינו מתחיל מ-0״. האם הוא צודק? מאיזה ערך מתחיל ציר ה-{L('y')}? "
                "מדוע, לדעתכם, בחרו לשרטט את הגרף כך?",
                "מה היה מחיר הכרטיס בשנת 2022?",
                "באילו שלוש שנים רצופות מחיר הכרטיס לא השתנה?",
                "בכמה ש״ח עלה מחיר הכרטיס מ-2019 עד 2026?",
            ]) + "</div>" + fig(g9) + "</div>")
    # 10
    pts10 = ([dict(x=i + 1, y=v, kind="fill", color=RED) for i, v in enumerate(ART)] +
             [dict(x=i + 1, y=v, kind="hollow", color=BLUE) for i, v in enumerate(MUSIC)])
    g10 = plane(0, 6, 0, 18, 46, 13, range(1, 6), range(0, 19, 2), xlabels=dl,
                ytitle="מספר התלמידים", xtitle="יום בשבוע", pts=pts10)
    e10 = ex(10, "הגרף מציג כמה תלמידים השתתפו בכל אחד מהימים (א׳–ה׳) בשני חוגים: "
                 "חוג ציור (<b style='color:#c0392b'>●</b>) וחוג מוזיקה (<b style='color:#1f4fbf'>○</b>).",
             '<div class="row"><div class="q">' + parts([
                 "כמה תלמידים השתתפו בחוג ציור ביום ה׳?",
                 "באיזה יום מספר המשתתפים בחוג מוזיקה הוא הגדול ביותר?",
                 "באילו ימים משתתפים בחוג ציור יותר תלמידים מאשר בחוג מוזיקה?",
                 "כמה תלמידים השתתפו בסך הכול בחוג ציור במהלך חמשת הימים?",
                 "באיזה יום ההפרש בין מספר המשתתפים בשני החוגים הוא הגדול ביותר? מהו ההפרש?",
             ]) + "</div>" + fig(g10) + "</div>")
    note = (LEGEND + '<div class="note"><p><b>תזכורת:</b> כל נקודה בגרף מייצגת שני נתונים — שיעור ה-'
            f'{L("x")} ושיעור ה-{L("y")}. לפני כל שאלה בודקים מה מייצג כל ציר, ואילו יחידות מופיעות עליו. '
            f'ציר שאינו מתחיל מ-0 מופיע כשכל הערכים רחוקים מ-0.</p>'
            '<p>פותרים במחברת ומציגים את דרך הפתרון; במערכות הצירים הריקות אפשר לסמן ישירות על הדף.</p></div>')
    inner = (NAMELINE + note + "<h2>קריאת גרפים · עמ׳ 29–34</h2>" + e6 + e7 + e8 + e9 + e10)
    return page("דף עבודה 1ב׳ — קריאת גרפים", SUB + " · עמ׳ 29–34", inner)


# ---------------------------------------------------------------- תשובות
def build_answers():
    dl = days_labels()
    a7 = plane(0, 6, 0, 45, 36, 5.2, range(1, 6), range(0, 46, 5), xlabels=dl, w=208,
               ytitle="מספר דקות", xtitle="יום בשבוע",
               pts=[dict(x=i + 1, y=v) for i, v in enumerate(MINUTES)])
    c7 = plane(0, 6, 0, 45, 36, 5.2, range(1, 6), range(0, 46, 5), xlabels=dl, w=208,
               ytitle="מספר דקות", xtitle="יום בשבוע",
               pts=[dict(x=i + 1, y=v) for i, v in enumerate(ex7c)])
    d8 = plane(0, 35, 0, 160, 7, 1.5, range(5, 36, 5), range(0, 161, 20), w=208,
               ytitle="מחיר בש״ח", xtitle="נפח בליטרים",
               pts=[dict(x=k, y=v - 20) for k, v in BAGS.items()])
    A = []
    A.append("<h2>חלק א׳ — שטחים במערכת צירים</h2><div class='ans'><ol>")
    A.append(f"<li><b>1.</b> א. אורך צלע 3, היקף 12, שטח 9. "
             f"ב. {L('AB = 3')}, {L('BC = 5')}, היקף 16, שטח 15.</li>")
    A.append(f"<li><b>2.</b> א. דנה צודקת. הקודקודים האחרים הם {L('(8, 1)')} ו-{L('(2, 4)')}: "
             f"לכל אחד מהם שיעור אחד משותף עם {L('P')} ושיעור אחד משותף עם {L('R')}. "
             f"ב. אורך 8 − 2 = 6, רוחב 4 − 1 = 3, שטח 6 · 3 = 18.</li>")
    A.append(f"<li><b>3.</b> א. {L('6')} (גובה 6 − 2 = 4; רוחב {L('20 : 4 = 5')}; {L('1 + 5 = 6')}). "
             f"ב. {L('4')} (רוחב 7 − 2 = 5; גובה {L('15 : 5 = 3')}; {L('1 + 3 = 4')}). "
             f"ג. {L('11')} (גובה 3 − 1 = 2; רוחב {L('14 : 2 = 7')}; {L('4 + 7 = 11')}).</li>")
    A.append(f"<li><b>4.</b> א. {L('B(4, 8)')}, {L('C(4, 0)')}. ב. השיעור {L('x = 8')} של {L('A')} הוא שתי צלעות, "
             f"והשיעור {L('y = 4')} הוא צלע אחת, לכן צלע הריבוע היא 4. שטח הצורה: {L('3 · 4 · 4 = 48')}.</li>")
    A.append(f"<li><b>5*.</b> {L('C(5, 5)')} — שטח 16; {L('C(6, 6)')} — שטח 25. "
             f"(אם צלע הריבוע היא {L('a')} אז {L('C(1 + a, 1 + a)')}; צריך {L('10 < a · a < 30')}, כלומר "
             f"{L('a = 4')} או {L('a = 5')}.)</li></ol></div>")
    A.append("<h2>חלק ב׳ — קריאת גרפים</h2><div class='ans'><ol>")
    A.append(f"<li><b>6.</b> א. ציר {L('x')}: יום בשבוע; ציר {L('y')}: מספר הספרים שהושאלו. "
             f"ב. {L('(ג׳, 10)')} — ביום ג׳ הושאלו 10 ספרים. ג. הכי הרבה: יום ד׳ (25); הכי מעט: יום ג׳ (10). "
             f"ד. ימים ב׳ ו-ה׳ (20 ספרים בכל אחד). ה. הנקודה {L('C')} עוברת מ-10 ל-20: {L('(ג׳, 20)')}.</li>")
    A.append(f"<li><b>7.</b> א. ראו גרף משמאל. ב. ביום ג׳ (15 — פחות מ-20) וביום ד׳ (40 — יותר מ-35). "
             f"ג. דוגמה (מתאימה כל בחירה שבה כל הערכים בין 20 ל-35 וביום ג׳ הערך הגדול מכולם): "
             f"25, 30, 35, 20, 28 (ימים א׳–ה׳ לפי הסדר) — ראו גרף משמאל.</li>")
    A.append(f"<li><b>8.</b> א. 80 ש״ח. ב. יעל לא צודקת: לתיק בנפח 20 ליטר ולתיק בנפח 25 ליטר אותו מחיר "
             f"(100 ש״ח), אף שהשני גדול יותר. ג. אפשר להסיר את {L('(20, 100)')} או את {L('(25, 100)')} "
             f"(אחת מהן). ד. המחירים החדשים: 40, 60, 80, 80, 120 — ראו גרף.</li>")
    A.append(f"<li><b>9.</b> א. כן; ציר ה-{L('y')} מתחיל מ-36. כל המחירים בגרף בין 38 ל-46, ולכן אין צורך "
             f"להתחיל מ-0 — כך ההבדלים בין השנים נראים בבירור. ב. 42 ש״ח. ג. 2023, 2024, 2025. "
             f"ד. {L('46 − 38 = 8')} ש״ח.</li>")
    A.append(f"<li><b>10.</b> א. 6. ב. יום ב׳ (14). ג. ימים א׳ ו-ג׳. "
             f"ד. {L('12 + 8 + 16 + 10 + 6 = 52')}. ה. יום ג׳; ההפרש {L('16 − 9 = 7')}.</li></ol></div>")
    figs = ('<div class="figs">' + fig(a7, "תשובה 7 א׳") + fig(c7, "תשובה 7 ג׳ (דוגמה)") +
            fig(d8, "תשובה 8 ד׳") + "</div>")
    inner = "".join(A) + figs
    return page("דף תשובות — נושא 1: מערכת צירים וגרפים", "למורה / להורה / לבדיקה עצמית אחרי הפתרון", inner)


def main():
    CUR_TOPIC[:] = [1]
    SRC.mkdir(parents=True, exist_ok=True)
    jobs = [("01a-areas", build_a()), ("01b-graphs", build_b()), ("01-answers", build_answers())]
    for name, html in jobs:
        (SRC / f"{name}.html").write_text(html, encoding="utf-8")
        subprocess.run(["node", str(ROOT / "tools" / "html2pdf.js"),
                        str(SRC / f"{name}.html"), str(OUT / f"{name}.pdf")], check=True)
        print("built", OUT / f"{name}.pdf")


if __name__ == "__main__":
    main()
