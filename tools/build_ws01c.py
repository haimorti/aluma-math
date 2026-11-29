#!/usr/bin/env python3
"""דף עבודה 1ג׳: השלמת שיעורים חסרים בפינות של מלבן (גרסת הדפסה של העמוד האינטראקטיבי).
שימוש: python3 tools/build_ws01c.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_ws01 as w1  # noqa: E402
from svgkit import L, build  # noqa: E402

BLUE, Q = "#1f4fbf", "#7c3aed"


def grid(rect=None, pts=(), dashed=False):
    polys = [(rect, "#fff3b0" if not dashed else "none", "#b58900")] if rect else []
    return w1.plane(0, 10, 0, 7, 22, 22, range(1, 11), range(1, 8), zero=True, polys=polys, pts=pts, w=265)


def P(x, y, lab, pos="bl"):
    dx = {"bl": -6, "br": 6, "tl": -6, "tr": 6}[pos]
    dy = {"bl": 17, "br": 17, "tl": -8, "tr": -8}[pos]
    unknown = "?" in lab
    return dict(x=x, y=y, kind="fill" if unknown else "dot", color=Q, label=lab, dx=dx, dy=dy,
                anchor="end" if pos[1] == "l" else "start")


R = lambda x1, y1, x2, y2: [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
# נתונים ובדיקות
assert (2, 4) == (2, 4) and 4 - 1 == 3
assert (9 - 2) * (5 - 1) == 28 and (6 - 1) * (6 - 2) == 20
assert 20 // (6 - 2) == 5 and 1 + 5 == 6 and (18 - 2 * 5) // 2 == 4 and 1 + 4 == 5
BOX = '<span class="blank"></span>'


def ans_pair(name):
    return f'{name}{L("( ____ , ____ )")}'


def build_ws():
    w1.LEVELS.clear()
    w1.LEVELS.update({1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3})
    ex, fig = w1.ex, w1.fig
    row = lambda q, f: '<div class="row"><div class="q">' + q + "</div>" + fig(f) + "</div>"
    out = []
    out.append(ex(1, "במלבן ABCD חסר שיעור אחד. השלימי:", row(
        f'<div class="p">{L("D( 2 , ____ )")}</div><div class="p">למה? D נמצאת בשורה של ____ , ולכן יש להן אותו ____ .</div>',
        grid(R(2, 1, 7, 4), [P(2, 1, "A(2, 1)"), P(7, 1, "B(7, 1)", "br"), P(7, 4, "C(7, 4)", "tr"), P(2, 4, "D(2, ?)", "tl")]))))
    out.append(ex(2, "במלבן ABCD חסר שיעור אחד. השלימי:", row(
        f'<div class="p">{L("C( ____ , 5 )")}</div><div class="p">למה? C נמצאת בדיוק מעל ____ , ולכן יש להן אותו ____ .</div>',
        grid(R(1, 2, 6, 5), [P(1, 2, "A(1, 2)"), P(6, 2, "B(6, 2)", "br"), P(6, 5, "C(?, 5)", "tr"), P(1, 5, "D(1, 5)", "tl")]))))
    out.append(ex(3, "נתונות שלוש פינות של המלבן ABCD. מצאי את הפינה D:", row(
        f'<div class="p">{ans_pair("D")}</div><div class="p">את x לקחתי מהפינה ____ , ואת y מהפינה ____ .</div>',
        grid(R(3, 1, 8, 3), [P(3, 1, "A(3, 1)"), P(8, 1, "B(8, 1)", "br"), P(8, 3, "C(8, 3)", "tr"), P(3, 3, "D(?, ?)", "tl")]))))
    out.append(ex(4, "נתונות שלוש פינות של המלבן ABCD. מצאי את הפינה B. שימי לב: הצלע AD על ציר ה-y.", row(
        f'<div class="p">{ans_pair("B")}</div>',
        grid(R(0, 2, 5, 6), [P(0, 2, "A(0, 2)", "br"), P(5, 2, "B(?, ?)", "br"), P(5, 6, "C(5, 6)", "tr"), P(0, 6, "D(0, 6)", "tr")]))))
    out.append(ex(5, f"{L('A(2, 1)')} ו-{L('C(9, 5)')} הן פינות <b>נגדיות</b> של מלבן ABCD. "
                     "סמני אותן במערכת הצירים, שרטטי את המלבן, ומצאי את שתי הפינות האחרות:", row(
        f'<div class="p">B (הימנית-התחתונה): {L("( ____ , ____ )")}</div>'
        f'<div class="p">D (השמאלית-העליונה): {L("( ____ , ____ )")}</div><div class="p">שטח המלבן: ____</div>',
        grid(None, [P(2, 1, "A(2, 1)"), P(9, 5, "C(9, 5)", "tl")]))))
    out.append(ex(6, f"{L('D(1, 6)')} ו-{L('B(6, 2)')} הן פינות <b>נגדיות</b> של מלבן ABCD. "
                     "A היא הפינה השמאלית-התחתונה. מצאי את A ואת C:", row(
        f'<div class="p">A: {L("( ____ , ____ )")}</div><div class="p">C: {L("( ____ , ____ )")}</div>',
        grid(None, [P(1, 6, "D(1, 6)", "tr"), P(6, 2, "B(6, 2)", "br")]))))
    out.append(ex(7, f"הפינה השמאלית-התחתונה של מלבן היא {L('A(2, 1)')}. אורך המלבן (ימינה) 5, ורוחבו (למעלה) 3. "
                     "מצאי את כל הפינות בלי לשרטט, ואחר כך בדקי בשרטוט במחברת:",
                     f'<div class="p">B (ימנית-תחתונה): {L("( ____ , ____ )")}</div>'
                     f'<div class="p">C (ימנית-עליונה): {L("( ____ , ____ )")}</div>'
                     f'<div class="p">D (שמאלית-עליונה): {L("( ____ , ____ )")}</div>'))
    out.append(ex(8, f"הפינה השמאלית-התחתונה של <b>ריבוע</b> היא {L('A(4, 2)')}, ואורך הצלע 4. מצאי את הפינה הנגדית C "
                     "ואת הפינה הימנית-התחתונה B:",
                     f'<div class="p">C: {L("( ____ , ____ )")}</div><div class="p">B: {L("( ____ , ____ )")}</div>'))
    out.append(ex(9, f"שטח המלבן ABCD הוא <b>20</b> משבצות. {L('A(1, 2)')} ו-{L('D(1, 6)')}. מצאי את שיעור ה-x של B. "
                     "<span class='small'>(השרטוט אינו בקנה מידה)</span>", row(
        '<div class="p">גובה המלבן: ____ &nbsp; אורך המלבן: ____</div>'
        f'<div class="p">B: {L("( ____ , 2 )")}</div>',
        w1.rect_fig("A(1, 2)", "B(?, 2)", "D(1, 6)", "C"))))
    out.append(ex(10, f"היקף המלבן ABCD הוא <b>18</b>. {L('A(2, 1)')} ו-{L('B(7, 1)')}. מצאי את שיעור ה-y של D. "
                      "<span class='small'>(השרטוט אינו בקנה מידה)</span>", row(
        '<div class="p">אורך המלבן: ____ &nbsp; רוחב המלבן: ____</div>'
        f'<div class="p">D: {L("( 2 , ____ )")}</div>',
        w1.rect_fig("A(2, 1)", "B(7, 1)", "D(2, ?)", "C"))))
    note = (w1.LEGEND + '<div class="note"><p><b>הכלל:</b> במלבן שצלעותיו מקבילות לצירים, פינות <b>באותה שורה</b> '
            '(צלע אופקית) — אותו <b style="color:#e8590c">y</b>; פינות <b>זו מעל זו</b> (צלע אנכית) — אותו '
            '<b style="color:#1f4fbf">x</b>. כל פינה חדשה לוקחת x מנקודה אחת ו-y מהשנייה.</p>'
            '<p>בתרגילים 1–4 פתרי קודם בעזרת הכלל, ורק אחר כך בדקי בספירת משבצות.</p></div>')
    inner = w1.NAMELINE + note + "<h2>השלמת שיעורים בפינות של מלבן · עמ׳ 26–28</h2>" + "".join(out)
    return w1.page("דף עבודה 1ג׳ — השלמת שיעורים", w1.SUB + " · עמ׳ 26–28", inner)


def build_answers():
    li = lambda n, t: f"<li><b>{n}.</b> {t}</li>"
    A = ["<div class='ans'><ol>",
         li(1, f"{L('D(2, 4)')}. D בשורה של C, ולכן אותו y = 4."),
         li(2, f"{L('C(6, 5)')}. C מעל B, ולכן אותו x = 6."),
         li(3, f"{L('D(3, 3)')}. x מ-A (3), y מ-C (3)."),
         li(4, f"{L('B(5, 2)')}. x מ-C (5), y מ-A (2)."),
         li(5, f"{L('B(9, 1)')}, {L('D(2, 5)')}. שטח: {L('(9 − 2) · (5 − 1) = 7 · 4 = 28')}."),
         li(6, f"{L('A(1, 2)')}, {L('C(6, 6)')}."),
         li(7, f"{L('B(7, 1)')}, {L('C(7, 4)')}, {L('D(2, 4)')} (ימינה: 2 + 5 = 7; למעלה: 1 + 3 = 4)."),
         li(8, f"{L('C(8, 6)')}, {L('B(8, 2)')} (4 + 4 = 8; 2 + 4 = 6)."),
         li("9*", f"גובה {L('6 − 2 = 4')}; אורך {L('20 : 4 = 5')}; x של B: {L('1 + 5 = 6')}, כלומר {L('B(6, 2)')}."),
         li("10*", f"אורך {L('7 − 2 = 5')}; {L('18 − 2 · 5 = 8')}, רוחב {L('8 : 2 = 4')}; y של D: {L('1 + 4 = 5')}, "
                   f"כלומר {L('D(2, 5)')}."),
         "</ol></div>"]
    return w1.page("דף תשובות — דף 1ג׳", "לבדיקה עצמית אחרי הפתרון", "".join(A))


def main():
    w1.CUR_TOPIC[:] = [1]
    build("01c-missing-coords", build_ws())
    build("01c-answers", build_answers())


if __name__ == "__main__":
    main()
