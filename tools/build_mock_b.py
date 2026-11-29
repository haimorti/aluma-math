#!/usr/bin/env python3
"""מבחן דמה ב׳ - זוויות (נושא 5), 50 נקודות, 30 דקות, לפי סגנון הספר. שימוש: python3 tools/build_mock_b.py"""
from build_ws05 import ang, angle_fig, cross_fig
from svgkit import BLUE, GREEN, HEB, L, NAMELINE, RED, build, fig, grid, parts, w1

LEVEL = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 3}
POINTS = {1: 8, 2: 8, 3: 8, 4: 8, 5: 8, 6: 10}
SUBT = {1: "א׳ מבוא וסימון", 2: "ב׳ השוואה וסוגי זוויות", 3: "ג׳ חוצה זווית", 4: "ד׳ סכום והפרש", 5: "ו׳ קודקודיות וצמודות",
        6: "ה׳ צמודות (אתגר)"}
assert sum(POINTS.values()) == 50
assert sum(p for q, p in POINTS.items() if LEVEL[q] == 1) == 24
KINDS = [25, 90, 170, 180, 60, 120, 91, 89]
K = lambda a: "חדה" if a < 90 else "ישרה" if a == 90 else "קהה" if a < 180 else "שטוחה"
assert 110 / 2 == 55 and 80 / 2 != 45 and 25 + 45 == 70 and 45 + 50 == 95 and 25 + 45 + 50 == 120 and 120 - 70 == 50
assert 2 * 30 == 60 and 180 - 125 == 55 and ((180 + 40) / 2, (180 - 40) / 2) == (110, 70)

F1 = angle_fig([("A", 15), ("D", 65), ("C", 120)], vname="B",
               arcs=[(15, 65, 28, "", BLUE), (65, 120, 34, "", RED), (15, 120, 48, "", GREEN)], w=220)
F4 = angle_fig([("A", 10), ("B", 35), ("C", 80), ("D", 130)], vname="O",
               arcs=[(10, 35, 40, "25°", BLUE), (35, 80, 34, "45°", RED), (80, 130, 34, "50°", GREEN)], w=240)
F5 = cross_fig(55, ["α", "125°", "β", "δ"], w=230)
F5S = cross_fig(55, ["55°", "125°", "55°", "125°"], w=210)
PT = lambda n: f'<span class="grey">({n} נק׳)</span> '


def ex(n, lead, body, star=False):
    tag = f'<span class="grey">[נושא 5 · {SUBT[n]}]</span> '
    return w1.ex(n, tag + PT(POINTS[n]) + lead, body, star)


def build_test():
    w1.LEVELS.clear(); w1.LEVELS.update(LEVEL)
    q = [
        ex(1, "בשרטוט שלוש קרניים היוצאות מהנקודה B.",
           '<div class="row"><div class="q">' + parts([
               "כתבי את שמות כל הזוויות שבשרטוט (שם אחד לכל זווית). (4)",
               f"מדוע אי אפשר לסמן כאן את אחת הזוויות {ang('B')}? (2)",
               f"איזו זווית היא סכום של שתי האחרות? כתבי את השוויון. (2)"]) + "</div>" + fig(F1) + "</div>"),
        ex(2, "קבעי לכל זווית אם היא חדה, ישרה, קהה או שטוחה (נקודה לכל זווית):",
           grid([f"{a}°" for a in KINDS], 4)),
        ex(3, "", parts([
            f"BD חוצה את {ang('ABC')}, ו-{L('∢ABC = 110°')}. חשבי את {ang('ABD')}. (3)",
            f"נתון {L('∢ABC = 80°')} ו-{L('∢ABD = 45°')}. האם BD חוצה את {ang('ABC')}? הסבירי. (3)",
            f"BD חוצה זווית שטוחה {ang('ABC')}. מה סוג הזוויות שהתקבלו? (2)"])),
        ex(4, f"בשרטוט נתון: {L('∢AOB = 25°, ∢BOC = 45°, ∢COD = 50°')}.",
           '<div class="row"><div class="q">' + parts([
               f"חשבי את {ang('AOC')}. (2)", f"חשבי את {ang('BOD')}. (2)", f"חשבי את {ang('AOD')}. (2)",
               "מה גודל הזווית בין מחוגי השעון בשעה 2:00? (2)"]) + "</div>" + fig(F4) + "</div>"),
        ex(5, "בשרטוט נחתכים שני ישרים. חשבי את α, β ו-δ, וכתבי נימוק לכל אחת. (2 נק׳ לכל זווית + 2 על הנימוקים)",
           '<div class="row"><div class="q">' + parts(["α =", "β =", "δ ="]) + "</div>" + fig(F5) + "</div>"),
        ex(6, "", parts([
            "שתי זוויות צמודות. אחת מהן גדולה מהשנייה ב-40°. מה גודל כל אחת מהן? הציגי דרך. (5)",
            "נכון או לא נכון: ״שתי זוויות חדות יכולות להיות זוויות צמודות.״ הסבירי. (5)"]), star=True),
    ]
    head = (NAMELINE + w1.LEGEND +
            '<div class="note"><p><b>מבחן דמה ב׳ — זוויות</b> · 50 נקודות · זמן מומלץ: <b>30 דקות</b>. '
            'בלי מד זווית. מציגות חישוב ונימוק. ליד כל שאלה כתוב לאיזה חלק בנושא היא שייכת.</p></div>')
    return w1.page("מבחן דמה ב׳ — זוויות", "נושא 5 · לא לפתוח את דף התשובות לפני הסיום", head + "".join(q))


def build_answers():
    A = ["<div class='ans'><ol>",
         f"<li><b>1.</b> א. {L('∢ABD, ∢DBC, ∢ABC')} (4). ב. בקודקוד B יש שלוש זוויות (2). "
         f"ג. {L('∢ABD + ∢DBC = ∢ABC')} (2).</li>",
         "<li><b>2.</b> " + " ; ".join(f"{HEB[i]}. {a}° {K(a)}" for i, a in enumerate(KINDS)) + "</li>",
         f"<li><b>3.</b> א. {L('110° : 2 = 55°')} (3). ב. לא: חצי מ-80° הוא 40°, לא 45° (3). ג. שתי זוויות ישרות (90°) (2).</li>",
         f"<li><b>4.</b> {L('∢AOC = 70°')}, {L('∢BOD = 95°')}, {L('∢AOD = 120°')}; בשעה 2:00 — {L('2 · 30° = 60°')} (2 לכל סעיף).</li>",
         f"<li><b>5.</b> {L('α = 180° − 125° = 55°')} (צמודות); {L('β = α = 55°')} (קודקודיות); "
         f"{L('δ = 125°')} (קודקודית ל-125°).</li>",
         f"<li><b>6*.</b> א. 110° ו-70°: {L('(180° − 40°) : 2 = 70°')}, {L('70° + 40° = 110°')} (5). "
         "ב. לא נכון: סכום צמודות הוא 180°, וסכום של שתי זוויות חדות קטן מ-180° (5).</li></ol></div>"]
    rows = "".join(f"<tr><td>{q}</td><td class='l'>{SUBT[q]}</td><td>{'★' * LEVEL[q]}</td><td>{POINTS[q]}</td>"
                   f"<td>&nbsp;</td></tr>" for q in POINTS)
    table = ('<h2>מחוון</h2><table class="tbl" style="width:100%"><tr><th>שאלה</th><th>חלק בנושא</th><th>רמה</th>'
             '<th>נק׳</th><th>הציון שלי</th></tr>' + rows +
             '<tr><td colspan="3"><b>סה״כ</b></td><td><b>50</b></td><td>&nbsp;</td></tr></table>'
             '<div class="note"><p>שאלה שנכשלה ← חוזרים לאותו חלק (א׳–ו׳) בדף עבודה 5 ובמדריך.</p></div>')
    return w1.page("פתרונות ומחוון — מבחן דמה ב׳ (זוויות)", "לבדיקה אחרי הפתרון",
                   "".join(A) + '<div class="figs">' + fig(F5S, "תשובה 5") + "</div>" + table)


def main():
    w1.CUR_TOPIC[:] = [5]
    build("06b-mock-angles", build_test())
    build("06b-mock-angles-answers", build_answers())


if __name__ == "__main__":
    main()
