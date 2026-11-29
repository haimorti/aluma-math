#!/usr/bin/env python3
"""דף עבודה 2ב: המשך נושא 2 - מספרים רציונליים על ציר המספרים, מספרים שלמים, נגדיים וערך מוחלט
(עמ' 45-58 בספר: שברים ועשרוניים על הציר, מספרים טבעיים ושלמים, ערך מוחלט והשוואתו, טענות והסברים).
תרגילים מקוריים בסגנון הספר. שימוש:  python3 tools/build_ws02b.py"""
from fractions import Fraction as F

from svgkit import (HEB, L, M, NAMELINE, SUB, build, fig, frac_html, grid, numline, parts, svg_num, txt, w1)

ex = w1.ex
T = lambda v, m="int": txt(v, m)
ABS = lambda v, m="int": "|" + txt(v, m, paren=False) + "|"
SYM = {"<": "&lt;", ">": "&gt;", "=": "="}
cmp_ = lambda a, b: "<" if a < b else (">" if a > b else "=")

CITIES = [("א׳", -120), ("ב׳", 45), ("ג׳", -310), ("ד׳", -8), ("ה׳", 200)]
LINE_A = dict(lo=-3, hi=3, step=F(1, 2), labeled={-3, -2, -1, 0, 1, 2, 3, F(-1, 2), F(3, 2)},
              boxes={F(-5, 2), F(-3, 2), F(1, 2), F(5, 2)}, cell=78, mode="frac")
LINE_B = dict(lo=-1, hi=1, step=F(1, 5), labeled={-1, F(-3, 5), 0, F(2, 5), 1},
              boxes={F(-4, 5), F(-2, 5), F(-1, 5), F(1, 5), F(3, 5), F(4, 5)}, cell=240, mode="dec")
LINE_C = dict(lo=-1, hi=1, step=F(1, 4), labeled={-1, F(-3, 4), 0, F(1, 4), 1},
              boxes={F(-1, 2), F(-1, 4), F(1, 2), F(3, 4)}, cell=240, mode="frac")
MARK = [("A", F(3, 2), "dec"), ("B", F(-5, 2), "dec"), ("C", F(-1, 2), "frac"), ("D", F(5, 2), "frac")]
EX4 = [(F(-1, 2), "dec", F(-1, 4), "dec"), (F(3, 4), "frac", F(2, 3), "frac"), (F(-7, 10), "dec", F(-3, 4), "frac"),
       (F(-13, 10), "dec", F(-6, 5), "frac"), (F(3, 2), "frac", F(7, 5), "dec"), (F(-1, 3), "frac", F(-3, 10), "dec"),
       (0, "int", F(-1, 100), "dec"), (F(-5, 2), "dec", F(-5, 2), "frac")]
EX5 = [(F(-1, 2), "dec"), (F(1, 4), "frac"), (F(-3, 2), "frac"), (0, "int"), (F(3, 4), "dec"), (F(-1, 4), "frac"),
       (1, "int")]
EX6 = [(12, "12"), (0, "0"), (-8, T(-8)), (F(7, 2), T(F(7, 2), "dec")), (F(-2, 3), T(F(-2, 3), "frac")),
       (3, frac_html(9, 3)), (-100, T(-100))]
EX7A = [(F(-5, 2), "dec"), (F(3, 4), "frac"), (F(-4, 3), "frac"), (0, "int"), (12, "int")]
EX7B = [14, 3, F(1, 2), 9]
EX8 = [(F(-7, 2), "dec"), (2, "int"), (0, "int"), (F(-5, 2), "frac"), (F(7, 4), "frac"), (-100, "int")]
EX9 = [("|−6|", "|+4|", 6, 4), ("(−6)", "(+4)", -6, 4), ("|−3|", "|+3|", 3, 3), ("|+0.5|", "|−0.75|", F(1, 2), F(3, 4)),
       ("(−10)", "(−100)", -10, -100), ("|−10|", "|−100|", 10, 100)]
EX10C = [-3, -2, -1, 0, 1, 2, 3]
EX11 = [(5, -2), (-6, -1), (-3, 4)]                    # (a, b) - מיקומים בקירוב
EX12 = [("הערך המוחלט של כל מספר הוא מספר חיובי.", False, "דוגמה נגדית: |0| = 0, ו-0 אינו חיובי."),
        ("המספר הגדול יותר הוא תמיד בעל הערך המוחלט הגדול יותר.", False,
         "דוגמה נגדית: (+2) > (−5), אבל |+2| = 2 קטן מ-|−5| = 5."),
        ("מבין שני מספרים נגדיים שונים, החיובי הוא הגדול יותר.", True,
         "החיובי נמצא מימין ל-0 והשלילי משמאל לו."),
        ("אם |a| = |b| אז a = b.", False, "דוגמה נגדית: a = 3 ו-b = −3 (מרחק 3 מ-0 משני הצדדים)."),
        ("הערך המוחלט של מספר שווה לערך המוחלט של המספר הנגדי לו.", True,
         "המספר ונגדיו נמצאים באותו מרחק מ-0.")]

KIB = [("א׳", -130), ("ב׳", -180), ("ג׳", -95), ("ד׳", -160), ("ה׳", -210)]
ROUTE_DOWN = ["ג׳", "א׳", "ד׳"]
ROUTE_UPDOWN = ["ד׳", "א׳", "ב׳"]
_h = dict(KIB)
assert all(_h[a] > _h[b] for a, b in zip(ROUTE_DOWN, ROUTE_DOWN[1:]))
assert _h[ROUTE_UPDOWN[0]] < _h[ROUTE_UPDOWN[1]] > _h[ROUTE_UPDOWN[2]]
assert -180 < -150 < -130 and -180 < -170 < -130
assert -8 < -6 and 2 > 0 and (2 - (-8)) > 6

# בדיקות
assert [cmp_(a, b) for a, _, b, _ in EX4] == ["<", ">", ">", "<", ">", "<", ">", "="]
srt = sorted(EX5, key=lambda t: t[0])
assert [t[0] for t in srt] == [F(-3, 2), F(-1, 2), F(-1, 4), 0, F(1, 4), F(3, 4), 1]
assert [abs(v) for v, _ in EX8] == [F(7, 2), 2, 0, F(5, 2), F(7, 4), 100]
assert [cmp_(a, b) for _, _, a, b in EX9] == [">", "<", "=", "<", ">", "<"]
assert sorted(CITIES, key=lambda c: c[1])[0][0] == "ג׳"
assert len([x for x in range(-20, 21) if abs(x) < 4]) == 7 and len([x for x in range(-20, 21) if abs(x) <= 2]) == 5
assert len([x for x in range(-20, 21) if abs(x) < 10]) == 19
assert [d / 2 for d in EX7B] == [7, F(3, 2), F(1, 4), F(9, 2)]


def box_vals(spec):
    lo, step = F(spec["lo"]), F(spec["step"])
    return sorted(F(b) for b in spec["boxes"])


def blank_line(spec):
    s = dict(spec)
    return numline(s["lo"], s["hi"], step=s["step"], labeled=s["labeled"], boxes=s["boxes"], cell=s["cell"],
                   mode=s["mode"], w=560)


def build_ws():
    w1.LEVELS.clear()
    w1.LEVELS.update({1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 1, 9: 2, 10: 2, 11: 2, 12: 3, 13: 2, 14: 3})
    e1 = ex(1, "ספירת השנים הנהוגה במרבית מדינות העולם מונה שנים אחרי תחילת הספירה כמספרים חיוביים, ושנים לפניה "
               "כמספרים שליליים. הנתונים להלן נבחרו לצורך התרגיל: בכל עיר נתונה שנת ההקמה.",
            '<div class="cmp" style="display:flex;flex-wrap:wrap;gap:6px 22px">' + "".join(
                f'<span class="it">עיר {n}: {abs(y)} {"לפני" if y < 0 else "אחרי"} הספירה</span>' for n, y in CITIES) +
            "</div>" + parts([
                "כתבו את שנת ההקמה של כל עיר כמספר מכוון.",
                "סדרו את הערים לפי שנת ההקמה, מהמוקדמת ביותר למאוחרת ביותר."]))
    e2 = ex(2, "השלימו בכל ציר את המספרים החסרים (המסגרות):",
            '<div class="lines">' + "".join(
                f'<div class="fig"><div class="cap">{HEB[i]}.</div>{blank_line(s)}</div>'
                for i, s in enumerate((LINE_A, LINE_B, LINE_C))) + "</div>")
    base = numline(-3, 3, step=F(1, 2), labeled={-3, -2, -1, 0, 1, 2, 3}, cell=78, w=560)
    e3 = ex(3, "סמנו על ציר המספרים את המספרים הבאים והוסיפו להם את האות המתאימה:",
            '<div class="lines">' + base + "</div>" +
            grid([L(f"{n} = {T(v, m)}") for n, v, m in MARK], 4, numbered=False))
    e4 = ex(4, "השלימו בכל סעיף את אחד הסימנים &lt; , &gt; , = כך שתתקבל טענה נכונה:",
            grid([L(T(a, ma) + '<span class="box"></span>' + T(b, mb))
                  for a, ma, b, mb in EX4], 4))
    e5 = ex(5, "סדרו מהקטן לגדול:",
            '<div class="p">' + L(",&nbsp; ".join(T(v, m) for v, m in EX5)) + "</div>")
    head = ('<table class="tbl"><tr><th>המספר</th><th>טבעי</th><th>שלם</th><th>אינו שלם</th></tr>' +
            "".join(f'<tr><td>{L(t)}</td><td style="min-width:62px">&nbsp;</td><td style="min-width:62px">&nbsp;</td>'
                    f'<td style="min-width:62px">&nbsp;</td></tr>' for _, t in EX6) + "</table>")
    e6 = ex(6, "המספרים הטבעיים הם 1, 2, 3 ... . המספרים השלמים הם הטבעיים, 0 והנגדיים לטבעיים. "
               "סמנו בכל שורה את כל מה שמתאים (מספר יכול להיות שייך ליותר מעמודה אחת):", head)
    e7 = ex(7, "", parts([
        "כתבו את המספר הנגדי לכל אחד מהמספרים: " + L(",&nbsp; ".join(T(v, m) for v, m in EX7A)) + ".",
        "מצאו שני מספרים נגדיים שהמרחק ביניהם על ציר המספרים הוא: " +
        L(",&nbsp; ".join(txt(d, "frac", paren=False, plus=False) for d in EX7B)) + " (בכל סעיף — זוג אחד).",
    ]))
    e8 = ex(8, "חשבו:", grid([L(ABS(v, m) + "=") for v, m in EX8], 3))
    e9 = ex(9, "השלימו את הסימן &lt; , &gt; או =. שימו לב להבדל בין ערך מוחלט לבין המספר עצמו:",
            grid([L(a + '<span class="box"></span>' + b) for a, b, _, _ in EX9], 3))
    e10 = ex(10, "", parts([
        f"מצאו את כל המספרים x שמקיימים {L('|x| = 7')}.", f"מצאו את כל המספרים x שמקיימים {L('|x| = 2.5')}.",
        f"מצאו את כל המספרים x שמקיימים {L('|x| = 0')}.", f"מצאו את כל המספרים x שמקיימים {L('|x| = −3')}.",
        f"כתבו את כל המספרים <b>השלמים</b> שהערך המוחלט שלהם קטן מ-4.",
        f"כמה מספרים שלמים הערך המוחלט שלהם קטן מ-10? הסבירו."]))
    lines11 = "".join(
        f'<div class="fig"><div class="cap">{HEB[i]}.</div>' +
        numline(-8, 8, ticks=False, show_zero=True, points=[(a, "a"), (b, "b")], cell=24, w=300) + "</div>"
        for i, (a, b) in enumerate(EX11))
    e11 = ex(11, "על כל ציר מסומנים המספרים a ו-b (המיקום בקירוב, בלי קנה מידה). בכל סעיף קבעו: "
                 "מי מהם גדול יותר? למי מהם ערך מוחלט גדול יותר?",
             '<div class="figs">' + lines11 + "</div>")
    e12 = ex(12, "עבור כל טענה קבעו אם היא נכונה או שגויה. אם היא שגויה — הציגו דוגמה נגדית. "
                 "אם היא נכונה — הסבירו בעזרת ציר המספרים.", parts([t for t, _, _ in EX12]), star=True)
    kib_txt = "".join(f'<span class="it">קיבוץ {n}: {L(T(h))} מ׳</span> ' for n, h in KIB)
    e13 = ex(13, "לפניכם הגבהים ביחס לפני הים של חמישה קיבוצים שכנים בעמק (נתוני התרגיל): " + kib_txt,
             parts(["הציעו שני גבהים משלכם <b>שנמצאים</b> בין הגובה של קיבוץ ב׳ לבין הגובה של קיבוץ א׳.",
                    "ציפור יוצאת מאחד הקיבוצים, ועפה ישירות לקיבוץ שני ומשם לקיבוץ שלישי. "
                    "הציעו מסלול (שלושה קיבוצים) שבו תנועת הציפור תהיה במגמת ירידה בלבד.",
                    "הציעו מסלול שבו הציפור עולה תחילה ואחר כך יורדת."]))
    e14 = ex(14, "בציר המספרים שלפניכם הנקודות A ו-B מייצגות שני מספרים (המיקום בקירוב, בלי קנה מידה).",
             '<div class="lines">' + numline(-10, 4, ticks=False, show_zero=True, tick_at={-6}, labeled={-6, 0},
                                             points=[(-8, "A"), (2, "B")], cell=34, w=420) + "</div>" +
             parts(["הציעו מספר שיכול להיות מיוצג על ידי A, ומספר שיכול להיות מיוצג על ידי B.",
                    f"נועה טוענת: ״הנקודה A יכולה לייצג מספרים שליליים הגדולים מ-{L(T(-6))}״. האם נועה צודקת? הסבירו.",
                    "דני טוען: ״ייתכן שהמרחק בין הנקודות A ו-B הוא 5״. האם דני צודק? הסבירו."]), star=True)
    note = (w1.LEGEND + '<div class="note"><p><b>תזכורת:</b> מספרים נגדיים נמצאים באותו מרחק מ-0 משני צדי 0. '
            'הערך המוחלט של מספר הוא המרחק שלו מ-0, ולכן הוא אינו שלילי. מספר שנמצא משמאל למספר אחר קטן ממנו.</p>'
            '<p>כדי למצוא תווית חסרה בציר: מצאו כמה חלקים שווים יש בין שני מספרים שרשומים, '
            'וחלקו את ההפרש ביניהם במספר החלקים.</p></div>')
    inner = (NAMELINE + note + "<h2>מספרים רציונליים, נגדיים וערך מוחלט · עמ׳ 45–58</h2>" +
             e1 + e2 + e3 + e4 + e5 + e6 + e7 + e8 + e9 + e10 + e11 + e12 + e13 + e14)
    return w1.page("דף עבודה 2ב — מספרים רציונליים, נגדיים וערך מוחלט", SUB + " · עמ׳ 45–58", inner)


def build_answers():
    A = ["<div class='ans'><ol>"]
    A.append("<li><b>1.</b> א. " + ", ".join(f"עיר {n}: {L(T(y))}" for n, y in CITIES) +
             ". ב. ג׳ (−310), א׳ (−120), ד׳ (−8), ב׳ (+45), ה׳ (+200).</li>")
    fa = ", ".join(L(T(v, "frac")) for v in box_vals(LINE_A))
    fb = ", ".join(L(T(v, "dec")) for v in box_vals(LINE_B))
    fc = ", ".join(L(T(v, "frac")) for v in box_vals(LINE_C))
    A.append(f"<li><b>2.</b> א. {fa}. ב. {fb}. ג. {fc}. (מהשמאל לימין. בסעיף ב׳ כל קפיצה היא 0.2, "
             "בסעיף ג׳ כל קפיצה היא רבע.)</li>")
    A.append("<li><b>3.</b> ראו את הציר להלן.</li>")
    A.append("<li><b>4.</b> " + " ; ".join(f"{HEB[i]}. {L(SYM[cmp_(a, b)])}" for i, (a, _, b, _) in enumerate(EX4)) +
             ". (השוו דרך ציר המספרים או המירו הכול לשברים/עשרוניים באותה צורה.)</li>")
    A.append("<li><b>5.</b> " + L(",&nbsp; ".join(T(v, m) for v, m in srt)) + "</li>")
    rows = []
    for v, t in EX6:
        names = []
        if v == int(v) and v > 0:
            names.append("טבעי")
        if v == int(v):
            names.append("שלם")
        else:
            names.append("אינו שלם")
        rows.append(f"{L(t)}: {' + '.join(names)}")
    A.append("<li><b>6.</b> " + " ; ".join(rows) + f" (שימו לב: {L(frac_html(9, 3) + ' = 3')}, לכן הוא טבעי ושלם).</li>")
    opp = ", ".join(L(T(-v, m)) for v, m in EX7A)
    dist = ", ".join(L(T(F(d, 2), "frac") + " ו-" + T(F(-d, 2), "frac")) for d in EX7B)
    A.append(f"<li><b>7.</b> א. {opp}. ב. " + " ; ".join(
        f"{HEB[i]}. {L(T(F(d, 2), 'frac' if F(d, 2).denominator != 2 else 'dec') + ' , ' + T(F(-d, 2), 'frac' if F(d, 2).denominator != 2 else 'dec'))}"
        for i, d in enumerate(EX7B)) + " (חצי מהמרחק לכל כיוון).</li>")
    A.append("<li><b>8.</b> " + " ; ".join(f"{HEB[i]}. {L(txt(abs(v), m, paren=False))}"
                                          for i, (v, m) in enumerate(EX8)) + "</li>")
    A.append("<li><b>9.</b> " + " ; ".join(f"{HEB[i]}. {L(SYM[cmp_(a, b)])}" for i, (_, _, a, b) in enumerate(EX9)) +
             ". (ב׳ ו-ה׳ משווים את המספרים עצמם; השאר — ערכים מוחלטים.)</li>")
    A.append(f"<li><b>10.</b> א. {L('7')} ו-{L('−7')}. ב. {L('2.5')} ו-{L('−2.5')}. ג. 0 בלבד. "
             f"ד. אין — הערך המוחלט אינו יכול להיות שלילי. ה. {L(', '.join(T(v) for v in EX10C))} (7 מספרים). "
             f"ו. 19 מספרים: מ-{L('−9')} עד {L('+9')}, כולל 0.</li>")
    A.append("<li><b>11.</b> " + " ; ".join(
        f"{HEB[i]}. הגדול יותר: {'a' if a > b else 'b'}; ערך מוחלט גדול יותר: {'a' if abs(a) > abs(b) else 'b'}"
        for i, (a, b) in enumerate(EX11)) + "</li>")
    A.append("<li><b>12*.</b> " + " ; ".join(f"{HEB[i]}. {'נכונה' if ok else 'שגויה'} — {why}"
                                              for i, (_, ok, why) in enumerate(EX12)) + "</li>")
    A.append("<li><b>13.</b> א. דוגמה: " + L(T(-150) + " ו-" + T(-170)) + " (כל מספר בין −180 ל-−130). "
             "ב. דוגמה: קיבוץ ג׳ ← א׳ ← ד׳ (−95, −130, −160: כל גובה קטן מקודמו). "
             "ג. דוגמה: ד׳ ← א׳ ← ב׳ (−160, −130, −180: קודם עולה ואז יורדת).</li>")
    A.append("<li><b>14*.</b> א. דוגמאות: " + L("A = " + T(-8)) + " ו-" + L("B = " + T(2)) + " (כל מספר שקטן מ-" + L(T(-6)) +
             " עבור A, וכל מספר חיובי עבור B). ב. נועה לא צודקת: A נמצאת משמאל ל-" + L(T(-6)) +
             ", ולכן A קטן מ-" + L(T(-6)) + ", ולא גדול ממנו. ג. דני לא צודק: המרחק של A מ-0 גדול מ-6, "
             "ו-B נמצאת מימין ל-0, לכן המרחק בין A ל-B גדול מ-6, ולא ייתכן שהוא 5.</li></ol></div>")

    base = numline(-3, 3, step=F(1, 2), labeled={-3, -2, -1, 0, 1, 2, 3}, cell=78, w=560,
                   points=[(v, n) for n, v, _ in MARK])
    figs = '<div class="figs">' + fig(base, "תשובה 3") + "</div>"
    return w1.page("דף תשובות — נושא 2ב", "לבדיקה עצמית אחרי הפתרון", "".join(A) + figs)


def main():
    w1.CUR_TOPIC[:] = [2]
    build("02b-rational-abs", build_ws())
    build("02b-answers", build_answers())


if __name__ == "__main__":
    main()
