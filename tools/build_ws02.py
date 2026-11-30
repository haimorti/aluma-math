#!/usr/bin/env python3
"""בונה את דף העבודה של נושא 2 (מספרים מכוונים וציר המספרים, עמ' 39-58) ואת דף התשובות.

חלק א' מבוסס על עמ' 39-43 של הספר (נבדקו). חלק ב' (נגדיים וערך מוחלט) מבוסס על ההגדרות
הרגילות בלבד - עמ' 44-58 טרם נבדקו.

שימוש:  python3 tools/build_ws02.py
תלוי ב-tools/build_ws01.py (עיצוב וכלי עזר משותפים) וב-tools/html2pdf.js.
"""
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_ws01 as w1  # noqa: E402  (CSS, page, ex, parts, L, fig, ...)
from fractions import Fraction as Fr  # noqa: E402
from svgkit import numline as nl2, txt as stxt  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "worksheets"
SRC = OUT / "src"

M = "−"  # סימן מינוס אמיתי


def n(v):
    """מספר מכוון בסוגריים בסגנון הספר: (+3), (−5); האפס ללא סימן."""
    if v == 0:
        return "0"
    return f"({'+' if v > 0 else M}{abs(v)})"


def lab(v):
    """תווית על ציר מספרים: +3, −5, 0."""
    return "0" if v == 0 else f"{'+' if v > 0 else M}{abs(v)}"


# ---------------------------------------------------------------- נתונים + בדיקות נכונות
TEMPS = {"א׳": -4, "ב׳": 2, "ג׳": -9, "ד׳": 0, "ה׳": -1}
SITES = {"אילת": 12, "ים המלח": -430, "הר הכרמל": 546, "הכינרת": -210}
CMP = [(-5, -2), (3, -9), (-8, -11), (0, -4), (-15, 1), (-20, -2), (7, -7), (-13, -14)]
CLAIMS = [(-4, 1), (-9, -12), (6, -10), (-3, -2), (-50, -5)]          # a < b ?

cmp_ans = ["<" if a < b else ">" for a, b in CMP]
assert cmp_ans == ["<", ">", ">", ">", "<", "<", ">", ">"]
claims_ans = [a < b for a, b in CLAIMS]
assert claims_ans == [True, False, False, True, True]
assert min(TEMPS, key=TEMPS.get) == "ג׳"
assert sorted(TEMPS.values()) == [-9, -4, -1, 0, 2]
assert [d for d, t in TEMPS.items() if t < 0] == ["א׳", "ג׳", "ה׳"]
assert sorted(SITES, key=SITES.get) == ["ים המלח", "הכינרת", "אילת", "הר הכרמל"]
assert max(-7, -1, 2) == 2 and max(-30, -24, -18) == -18 and max(-10, -6, -3) == -3
assert abs(-7) == 7 and abs(4) == 4 and abs(0) == 0 and abs(-12) == 12 and abs(-9) > abs(5)
assert [x for x in range(-10, 11) if abs(x) == 6] == [-6, 6]


EX3 = [dict(lo=-20, hi=10, step=5, lab={-20, -10, 0}, box={-15, -5, 5, 10}, cell=17, mode="int"),
       dict(lo=-3, hi=1, step=Fr(1, 2), lab={-2, -1}, box={-3, Fr(-5, 2), Fr(-1, 2), 0, 1}, cell=120, mode="dec"),
       dict(lo=-1, hi=1, step=Fr(1, 4), lab={Fr(-1, 2), Fr(1, 2)}, box={-1, Fr(-3, 4), 0, Fr(3, 4)}, cell=230, mode="frac")]
EX4 = [dict(lo=-3, hi=2, step=Fr(1, 2), lab={-2, 1}, pts=[(Fr(-5, 2), "A"), (Fr(-1, 2), "B"), (Fr(3, 2), "C")], cell=95, mode="dec"),
       dict(lo=-40, hi=20, step=10, lab={-40, 0}, pts=[(-30, "D"), (-10, "E"), (20, "F")], cell=8, mode="int")]
EX6 = [("״בין המספרים (−3) ל-(−2) אין אף מספר.״", False, "דוגמה נגדית: (−2.5) נמצא ביניהם."),
       ("״כל מספר שלילי קטן מכל מספר חיובי.״", True, "השליליים משמאל ל-0 והחיוביים מימין לו."),
       ("״מבין שני מספרים שליליים, הגדול הוא זה שהערך המוחלט שלו גדול.״", False,
        "דוגמה נגדית: |−9| > |−2| אבל (−9) < (−2)."),
       ("״אם a נמצא משמאל ל-b על ציר המספרים, אז a < b.״", True, "על הציר, משמאל פירושו קטן יותר."),
       ("״המספר הנגדי של מספר שלילי הוא תמיד חיובי.״", True, "הוא באותו מרחק מ-0, בצד השני — הצד החיובי.")]


def _vals(sp, key):
    return sorted(Fr(v) for v in sp[key])


# ---------------------------------------------------------------- ציר מספרים (SVG)
def numline(lo, hi, labels=(), boxes=(), points=(), cell=46, w=None):
    """ציר מספרים אופקי עם שנתות בכל מספר שלם. labels: ערכים עם תווית; boxes: ערכים שחסרה להם תווית
    (מסגרת להשלמה); points: רשימת (ערך, אות) לסימון נקודה."""
    Lm, Rm, H = 26, 36, 76
    W = Lm + (hi - lo) * cell + Rm
    X = lambda v: Lm + (v - lo) * cell
    y0 = 38
    size = f"width:{w}px;height:auto;" if w else ""
    o = [f'<svg class="plane" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" style="direction:ltr;{size}" {w1.FONT}>']
    xe = X(hi) + 22
    o.append(f'<line x1="{X(lo)-16}" y1="{y0}" x2="{xe}" y2="{y0}" stroke="#2e7d32" stroke-width="2.2"/>')
    o.append(f'<polygon points="{xe+7},{y0} {xe-3},{y0-5} {xe-3},{y0+5}" fill="#2e7d32"/>')
    for v in range(lo, hi + 1):
        o.append(f'<line x1="{X(v)}" y1="{y0-6}" x2="{X(v)}" y2="{y0+6}" stroke="#2e7d32" stroke-width="2"/>')
        if v in labels:
            col = "#c0392b" if v < 0 else ("#1f4fbf" if v > 0 else "#111")
            o.append(f'<text x="{X(v)}" y="{y0+25}" text-anchor="middle" font-size="13.5" '
                     f'font-weight="bold" fill="{col}">{lab(v)}</text>')
        if v in boxes:
            o.append(f'<rect x="{X(v)-15}" y="{y0+12}" width="30" height="23" fill="#fff" '
                     f'stroke="#1f3a8a" stroke-width="1.6"/>')
    for v, name in points:
        o.append(f'<circle cx="{X(v)}" cy="{y0}" r="5.6" fill="{w1.RED}"/>')
        o.append(f'<text x="{X(v)}" y="{y0-12}" text-anchor="middle" font-size="14" font-weight="bold">{name}</text>')
    o.append("</svg>")
    return "".join(o)


EXTRA_CSS = """
.cmp { display: flex; flex-wrap: wrap; gap: 8px 22px; margin: 4px 0 2px; }
.cmp .it { white-space: nowrap; }
.box { display: inline-block; width: 24px; height: 20px; border: 1.5px solid #1f3a8a; background: #fff;
       vertical-align: middle; margin: 0 5px; border-radius: 2px; }
.grey { color: #666; font-size: 9.5pt; font-weight: normal; }
.lines { display: flex; flex-direction: column; gap: 2px; margin: 4px 0; }
.lines .fig { display: flex; align-items: center; gap: 8px; text-align: right; }
.lines .fig .cap { margin: 0; min-width: 22px; }
"""
w1.CSS += EXTRA_CSS


def cmp_row(items):
    """items: רשימת זוגות (a, b) -> 'א. (a) □ (b)'"""
    out = ['<div class="cmp">']
    for i, (a, b) in enumerate(items):
        out.append(f'<span class="it"><b>{w1.HE[i]}.</b> {w1.L(n(a) + "<span class=box></span>" + n(b))}</span>')
    out.append("</div>")
    return "".join(out)


def line_fig(cap, svg):
    return f'<div class="fig"><div class="cap">{cap}</div>{svg}</div>'


L = w1.L
SUB = w1.SUB


# ---------------------------------------------------------------- דף העבודה
def build_ws():
    w1.LEVELS.clear()
    w1.LEVELS.update({1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 3, 7: 2, 8: 1, 9: 2, 10: 1, 11: 2, 12: 1, 13: 2,
                      14: 1, 15: 2})
    e1 = w1.ex(1,f"מעלית בבניין עוצרת בכל הקומות מ-{L(n(-4))} עד {L(n(6))}. קומת הכניסה היא קומה 0.",
               w1.parts([
                   "כתבו את מספרי כל הקומות שנמצאות מתחת לקומת הכניסה, בעזרת סימן המינוס.",
                   "כמה קומות יש מעל קומת הכניסה?",
                   f"איזו קומה גבוהה יותר: {L(n(-3))} או {L(n(-1))}? הסבירו.",
               ]))
    e2 = w1.ex(2, "כתבו כל אחד מהנתונים הבאים בעזרת סימן הפלוס או סימן המינוס:",
               w1.parts([
                   "15 מטרים מתחת לפני הים.",
                   "טמפרטורה של 8 מעלות מתחת לאפס.",
                   "חוב של 120 ש״ח בחשבון הבנק (״מינוס בבנק״).",
                   "25 מטרים מעל פני הים.",
                   "שלוש קומות מעל קומת הכניסה.",
               ]))
    e3 = w1.ex(3, "השלימו את המספרים החסרים (במסגרות). שימו לב: בכל ציר הקפיצה בין שנתות שונה, ולא תמיד 0 רשום!",
               '<div class="lines">' + "".join(
                   line_fig(w1.HE[i] + ".", nl2(sp["lo"], sp["hi"], step=sp["step"], labeled=sp["lab"], boxes=sp["box"],
                                                cell=sp["cell"], mode=sp["mode"], w=560))
                   for i, sp in enumerate(EX3)) + "</div>")
    e4 = w1.ex(4, "כתבו את המספר שמייצגת כל נקודה. קבעו קודם כמה שווה כל קפיצה בין שתי שנתות.",
               '<div class="lines">' + "".join(
                   line_fig(w1.HE[i] + ".", nl2(sp["lo"], sp["hi"], step=sp["step"], labeled=sp["lab"],
                                                points=sp["pts"], cell=sp["cell"], mode=sp["mode"], w=560))
                   for i, sp in enumerate(EX4)) + "</div>")
    e5 = w1.ex(5, "לכל אחד מהמספרים הבאים קבעו: האם הוא נמצא בחלק החיובי של ציר המספרים, בחלק השלילי, "
                  "או שאינו חיובי ואינו שלילי?",
               '<div class="cmp">' + "".join(
                   f'<span class="it"><b>{w1.HE[i]}.</b> {L(n(v))}</span>'
                   for i, v in enumerate([-7, 3, 0, -12, 9, -1])) + "</div>")
    e6 = w1.ex(6, "קבעו אם כל טענה נכונה או שגויה. אם נכונה — הסבירו בעזרת ציר המספרים; אם שגויה — הציגו דוגמה נגדית.",
               w1.parts([t for t, _, _ in EX6]), star=True)
    e7 = w1.ex(7, "",
               w1.parts([
                   f"איזו טמפרטורה נמוכה יותר: {L(n(-15) + '°C')} או {L(n(-6) + '°C')}? הסבירו.",
                   f"איזו טמפרטורה נמוכה יותר: {L(n(4) + '°C')} או {L(n(-20) + '°C')}?",
                   f"הציעו טמפרטורה שלילית משלכם שהיא גבוהה מ-{L(n(-8) + '°C')}.",
                   f"הציעו טמפרטורה שלילית משלכם שהיא נמוכה מ-{L(n(-13) + '°C')}.",
               ]))
    e8 = w1.ex(8, "בכל סעיף קבעו מהו המספר הגדול ביותר:",
               '<div class="cmp">' + "".join(
                   f'<span class="it"><b>{w1.HE[i]}.</b> {L(", ".join(n(v) for v in t))}</span>'
                   for i, t in enumerate([(-7, -1, 2), (-30, -24, -18), (-10, -6, -3)])) + "</div>")
    e9 = w1.ex(9, "בכל ציר מספרים חסרות חלק מהשנתות. סמנו בקירוב את הספרה 0 על כל אחד מהצירים:",
               '<div class="lines">' +
               line_fig("א.", numline(-2, 2, labels={1, 2}, cell=48)) +
               line_fig("ב.", numline(-3, 1, labels={-3, -2}, cell=48)) +
               line_fig("ג.", numline(-1, 3, labels={-1, 3}, cell=48)) + "</div>")
    e10 = w1.ex(10, "השלימו בכל סעיף את אחד הסימנים &lt; או &gt; כך שתתקבל טענה נכונה:", cmp_row(CMP))
    e11 = w1.ex(11, "עבור כל טענה קבעו אם היא נכונה או שגויה:",
                '<div class="cmp">' + "".join(
                    f'<span class="it"><b>{["i", "ii", "iii", "iv", "v"][i]}.</b> {L(n(a) + " &lt; " + n(b))}</span>'
                    for i, (a, b) in enumerate(CLAIMS)) + "</div>")
    tbl = ('<table class="tbl"><tr><th>יום</th>' + "".join(f"<td>{d}</td>" for d in TEMPS) + "</tr>"
           '<tr><th>טמפרטורה בבוקר (°C)</th>' +
           "".join(f"<td>{L(n(t)) if t else '0'}</td>" for t in TEMPS.values()) + "</tr></table>")
    e12 = w1.ex(12, "בעיר מסוימת נמדדה הטמפרטורה בכל בוקר של חמישה ימי חורף:",
                tbl + w1.parts([
                    "באיזה יום הטמפרטורה הייתה הנמוכה ביותר?",
                    "סדרו את הטמפרטורות מהנמוכה ביותר לגבוהה ביותר.",
                    "באילו ימים הטמפרטורה הייתה מתחת ל-0°C?",
                ]))
    e13 = w1.ex(13, "גובה מקום ביחס לפני הים מסומן ב-0. מקומות גבוהים מפני הים מקבלים מספרים חיוביים, "
                    "ומקומות נמוכים מפני הים — מספרים שליליים. לפניכם כמה מקומות בישראל "
                    "(הגבהים בקירוב, במטרים):",
                '<div class="cmp">' + "".join(
                    f'<span class="it"><b>{w1.HE[i]}.</b> {name}: {L(n(h))}</span>'
                    for i, (name, h) in enumerate(SITES.items())) + "</div>" +
                '<div class="p">סדרו את המקומות מהנמוך ביותר לגבוה ביותר.</div>')
    note = (w1.LEGEND + '<div class="note"><p><b>תזכורת (מהספר):</b> מספרים חיוביים נכתבים בסוגריים עם סימן פלוס, '
            f'למשל {L(n(3))}, ומספרים שליליים בסוגריים עם סימן מינוס, למשל {L(n(-5))}. '
            'המספר 0 אינו חיובי ואינו שלילי. מספר הנמצא משמאל למספר אחר על ציר המספרים קטן ממנו.</p>'
            '<p>פותרים במחברת ומציגים את דרך הפתרון; בצירים שבדף אפשר לסמן ולכתוב ישירות.</p></div>')
    e14 = w1.ex(14, "",
                w1.parts([
                    "כתבו את המספר הנגדי של כל אחד מהמספרים: " +
                    L(", ".join(n(v) for v in [5, -8, -13, 20, 0])) + ".",
                    f"קבעו אם נכון או שגוי: (1) {L(n(-6))} ו-{L(n(6))} הם מספרים נגדיים. "
                    f"(2) {L(n(-3))} ו-{L(n(-5))} הם מספרים נגדיים. (3) המספר הנגדי של 0 הוא 0.",
                ]))
    e15 = w1.ex(15, "",
                w1.parts([
                    "חשבו: " + L("|−7|") + " , " + L("|+4|") + " , " + L("|0|") + " , " + L("|−12|") + " .",
                    "מהם שני המספרים שהערך המוחלט של כל אחד מהם הוא 6?",
                    f"איזה ערך מוחלט גדול יותר: {L('|−9|')} או {L('|+5|')}? הסבירו בעזרת ציר המספרים.",
                ]))
    noteB = ('<div class="note"><p><b>תזכורת:</b> מספרים נגדיים נמצאים על ציר המספרים באותו מרחק מ-0, '
             'כל אחד בצד אחר של 0. הערך המוחלט של מספר הוא המרחק שלו מ-0 על ציר המספרים.</p></div>')
    inner = (w1.NAMELINE + note +
             "<h2>מספרים מכוונים וציר המספרים · עמ׳ 39–43</h2>" +
             e1 + e2 + e3 + e4 + e5 + e6 + e7 + e8 + e9 + e10 + e11 + e12 + e13 +
             '<h2>מספרים נגדיים וערך מוחלט · עמ׳ 45–58</h2>' + noteB + e14 + e15)
    return w1.page("דף עבודה 2 — מספרים מכוונים וציר המספרים", SUB + " · עמ׳ 39–58", inner)


# ---------------------------------------------------------------- תשובות
def build_answers():
    A = ["<h2>חלק א׳ — מספרים מכוונים וציר המספרים</h2><div class='ans'><ol>"]
    A.append(f"<li><b>1.</b> א. {L(', '.join(n(v) for v in [-1, -2, -3, -4]))}. ב. 6 קומות. "
             f"ג. {L(n(-1))} (היא קרובה יותר ל-0, ולכן נמצאת מימין ל-{L(n(-3))} על הציר).</li>")
    A.append(f"<li><b>2.</b> א. {L(n(-15))}. ב. {L(n(-8) + '°C')}. ג. {L(n(-120))} ש״ח. ד. {L(n(25))}. ה. {L(n(3))}.</li>")
    A.append("<li><b>3.</b> " + " ; ".join(
        f"{w1.HE[i]}. קפיצה {L(stxt(sp['step'], sp['mode'], paren=False, plus=False))}: " +
        L(", ".join(stxt(v, sp["mode"], paren=False) for v in _vals(sp, "box")))
        for i, sp in enumerate(EX3)) + " (משמאל לימין).</li>")
    A.append("<li><b>4.</b> " + " ; ".join(
        f"{w1.HE[i]}. " + ", ".join(L(nm + " = " + stxt(v, sp["mode"])) for v, nm in sp["pts"])
        for i, sp in enumerate(EX4)) + "</li>")
    A.append(f"<li><b>5.</b> א. שלילי. ב. חיובי. ג. 0 אינו חיובי ואינו שלילי. ד. שלילי. ה. חיובי. ו. שלילי.</li>")
    A.append("<li><b>6*.</b> " + " ; ".join(f"{w1.HE[i]}. {'נכונה' if ok else 'שגויה'} — {why}"
                                            for i, (_, ok, why) in enumerate(EX6)) + "</li>")
    A.append(f"<li><b>7.</b> א. {L(n(-15) + '°C')} (רחוקה יותר מ-0 בצד השלילי). ב. {L(n(-20) + '°C')} "
             f"(שלילית, ולכן נמוכה מכל טמפרטורה חיובית). ג. דוגמה: {L(n(-5) + '°C')} "
             f"(כל מספר שלילי גדול מ-{L(n(-8))}, כלומר בין {L(n(-8))} ל-0). "
             f"ד. דוגמה: {L(n(-20) + '°C')} (כל מספר שקטן מ-{L(n(-13))}).</li>")
    A.append(f"<li><b>8.</b> א. {L(n(2))}. ב. {L(n(-18))}. ג. {L(n(-3))}.</li>")
    A.append("<li><b>9.</b> א. 0 הוא השנתה הראשונה משמאל ל-" + L(lab(1)) + ". ב. 0 הוא השנתה השנייה מימין ל-" +
             L(lab(-2)) + ". ג. 0 הוא השנתה הראשונה מימין ל-" + L(lab(-1)) + ". (ראו צירים להלן.)</li>")
    sym = {"<": "&lt;", ">": "&gt;"}
    A.append("<li><b>10.</b> " + " ; ".join(f"{w1.HE[i]}. {L(sym[c])}" for i, c in enumerate(cmp_ans)) + "</li>")
    A.append("<li><b>11.</b> " + " ; ".join(f"{L(['i', 'ii', 'iii', 'iv', 'v'][i] + '.')} {'נכון' if t else 'שגוי'}"
                                           for i, t in enumerate(claims_ans)) + "</li>")
    srt = " &lt; ".join(n(v) if v else "0" for v in sorted(TEMPS.values()))
    A.append(f"<li><b>12.</b> א. יום ג׳ ({L(n(-9))}). ב. {L(srt)}. ג. בימים א׳, ג׳ ו-ה׳.</li>")
    srt2 = " ← ".join(f"{k} {L(n(SITES[k]))}" for k in sorted(SITES, key=SITES.get))
    A.append(f"<li><b>13.</b> מהנמוך לגבוה: {srt2}.</li></ol></div>")
    A.append("<h2>חלק ב׳ — נגדיים וערך מוחלט</h2><div class='ans'><ol>")
    A.append(f"<li><b>14.</b> א. {L(', '.join(n(v) if v else '0' for v in [-5, 8, 13, -20, 0]))}. "
             "ב. (1) נכון. (2) שגוי. (3) נכון.</li>")
    A.append(f"<li><b>15.</b> א. {L('7 , 4 , 0 , 12')}. ב. {L(n(6) + ' , ' + n(-6))}. "
             f"ג. {L('|−9|')} גדול יותר: {L('|−9| = 9')} ו-{L('|+5| = 5')} — {L(n(-9))} רחוק יותר מ-0 מ-{L(n(5))}.</li></ol></div>")
    figs = ('<div class="lines">' +
            line_fig("9 א׳", numline(-2, 2, labels={1, 2}, points=[(0, "0")], cell=44)) +
            line_fig("9 ב׳", numline(-3, 1, labels={-3, -2}, points=[(0, "0")], cell=44)) +
            line_fig("9 ג׳", numline(-1, 3, labels={-1, 3}, points=[(0, "0")], cell=44)) + "</div>")
    return w1.page("דף תשובות — נושא 2: מספרים מכוונים וציר המספרים",
                   "לבדיקה עצמית אחרי הפתרון", "".join(A) + figs)


def main():
    w1.CUR_TOPIC[:] = [2]
    SRC.mkdir(parents=True, exist_ok=True)
    for name, html in (("02-directed-numbers", build_ws()), ("02-answers", build_answers())):
        (SRC / f"{name}.html").write_text(html, encoding="utf-8")
        subprocess.run(["node", str(ROOT / "tools" / "html2pdf.js"),
                        str(SRC / f"{name}.html"), str(OUT / f"{name}.pdf")], check=True)
        print("built", OUT / f"{name}.pdf")


if __name__ == "__main__":
    main()
