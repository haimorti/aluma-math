#!/usr/bin/env python3
"""חוברת מקוצרת: 20 תרגילים נבחרים מהחוברת המתוקנת, בסדר העבודה המומלץ, עם תשובות והסברים.
מספרי התרגילים זהים לחוברת המלאה. שימוש: python3 tools/build_short.py -> worksheets/packet-short.pdf"""
import re
import subprocess

import build_v2 as V
from build_v2 import w1

PICK = [(5, [1, 3, 6, 9, 14, 18, 17]), (3, [1, 2, 4, 7]), (2, [1, 4, 5, 8]), (4, [2, 6, 7]), (1, [1, 4, 7])]
TIME = {5: 35, 3: 25, 2: 20, 4: 20, 1: 20}
NOTE = {2: "בתרגיל 8 מספיק לפתור את סעיפים א, ב ו-ד."}


def keep_sections(html, keep, tag_re):
    def f(mo):
        n = int(re.search(tag_re, mo.group(0)).group(1))
        return mo.group(0) if n in keep else ""
    return f


def filt_ex(html, keep):
    html = re.sub(r'<section class="ex">.*?</section>', keep_sections(html, keep, r'class="num(?: star)?">(\d+)'), html, flags=re.S)
    return re.sub(r"<h2>[^<]*(?:<span[^>]*>[^<]*</span>)?[^<]*</h2>(?=\s*(?:<h2>|</body>))", "", html)


def filt_exp(html, keep):
    return re.sub(r'<section class="exp"><h3>תרגיל (\d+)</h3>.*?</section>',
                  lambda mo: mo.group(0) if int(mo.group(1)) in keep else "", html, flags=re.S)


def filt_ans(html, keep):
    return re.sub(r"<li><b>(\d+)\*?\.</b>.*?</li>", lambda mo: mo.group(0) if int(mo.group(1)) in keep else "", html, flags=re.S)


def plan_page(pages=None):
    rows = "".join(
        f"<tr><td><b>{i + 1}</b></td><td>נושא {t} · {V.TITLES[t] if hasattr(V, 'TITLES') else ''}</td>"
        f"<td>{', '.join(map(str, ns))}</td><td>{(pages or {}).get(t, '')}</td><td>{TIME[t]} דק׳</td><td style='width:60px'>&nbsp;</td></tr>"
        for i, (t, ns) in enumerate(PICK))
    body = (w1.NAMELINE +
            '<div class="note"><p><b>מה יש כאן:</b> 20 תרגילים נבחרים מהחוברת המלאה — מכל נושא שאלות שמייצגות את המבחן, '
            'בינוניות (★★) וגבוהות (★★★). מספרי התרגילים זהים לחוברת המלאה.</p>'
            '<p><b>איך עובדים:</b> פותרים תרגיל ← בודקים בפרק ״תשובות״ ← אם טעית: קוראים בפרק ״הסברים״, מתקנים, '
            'ורושמים במחברת הטעויות (השאלה · מה טעיתי · הכלל הנכון).</p>'
            '<p><b>הסדר:</b> זוויות קודם (החלק הגדול ברשימה של המורה), ואז חיבור, מספרים מכוונים, הרחבת מערכת הצירים ומערכת צירים. '
            '5 דקות הפסקה בין נושאים. בסך הכול כשעתיים.</p>'
            '<p><b>מחר בבוקר:</b> רק דף הסיכום (העמוד הבא) ומחברת הטעויות.</p></div>'
            '<table class="tbl" style="width:100%"><tr><th>#</th><th>נושא</th><th>תרגילים</th><th>עמודים</th><th>זמן</th><th>✓</th></tr>'
            + rows + "</table>")
    w1.CUR_TOPIC[:] = []
    return w1.page("תוכנית ההכנה — 20 תרגילים", "מבחן במתמטיקה · יום רביעי 2.12.2026", body)


def stamp(path):
    """מספר עמוד גדול ורציף בתחתית כל עמוד (במרכז, מעל שורת התחתית)."""
    import io
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    r = PdfReader(str(path)); w = PdfWriter(); total = len(r.pages)
    for i, pg in enumerate(r.pages, 1):
        W_, H_ = float(pg.mediabox.width), float(pg.mediabox.height)
        buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W_, H_))
        c.setFillColorRGB(0.12, 0.23, 0.54); c.circle(W_ / 2, 30, 13, fill=1, stroke=0)
        c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 12); c.drawCentredString(W_ / 2, 26, str(i))
        c.setFillColorRGB(0.4, 0.4, 0.4); c.setFont("Helvetica", 7); c.drawCentredString(W_ / 2, 10, f"{i} / {total}")
        c.save(); buf.seek(0)
        pg.merge_page(PdfReader(buf).pages[0]); w.add_page(pg)
    with open(path, "wb") as f:
        w.write(f)


def main():
    import os
    os.environ['NO_LOCAL_PAGES'] = '1'   # מספור רציף מוטבע בסוף; בלי ״עמוד X מתוך Y״ של כל פרק
    import explain_v2 as X
    V.TITLES = X.TITLES
    full = {}
    for t, f, fa in ((1, V.t1, V.t1_ans), (2, V.t2, V.t2_ans), (3, V.t3, V.t3_ans), (4, V.t4, V.t4_ans), (5, V.t5, V.t5_ans)):
        w1.CUR_TOPIC[:] = [t]
        full[t] = (V.add_help(f(), t), fa())
    exps = {t: V.explain_page(t) for t in range(1, 6)}
    names = []
    V.build("s0-plan", plan_page()); names.append("s0-plan")
    for t, ns in PICK:
        html = filt_ex(full[t][0], set(ns))
        if t in NOTE:
            html = html.replace('<div class="note"><p>', f'<div class="note"><p><b>{NOTE[t]}</b></p><p>', 1)
        html = html.replace("פרק ״הסברים״ בסוף החוברת", "פרק ״הסברים״ בסוף החוברת המקוצרת")
        V.build(f"s-t{t}", html); names.append(f"s-t{t}")
    w1.CUR_TOPIC[:] = []
    ans = "".join(f"<h2>נושא {t} · {X.TITLES[t]}</h2>" + re.search(r"<div class='ans'>.*?</ol></div>", filt_ans(full[t][1], set(ns)), re.S).group(0)
                  for t, ns in PICK)
    V.build("s-ans", w1.page("תשובות", "בודקים אחרי כל תרגיל · אם טעית — לפרק ״הסברים״", ans)); names.append("s-ans")
    exp = "".join(f"<h2>נושא {t} · {X.TITLES[t]}</h2>" + "".join(re.findall(r'<section class="exp">.*?</section>', filt_exp(exps[t], set(ns)), re.S))
                  for t, ns in PICK)
    V.build("s-exp", w1.page("הסברים", "איך פותרים כל תרגיל, שלב אחר שלב · קוראים אחרי שניסית לבד", exp)); names.append("s-exp")
    # מספרי עמודים רציפים: התוכנית (1) ודף הסיכום (2), ואחריהם כל קובץ לפי הסדר
    from pypdf import PdfReader
    cnt = lambda n: len(PdfReader(str(V.OUT / f"{n}.pdf")).pages)
    start, pages = 3, {}
    for (t, _), n in zip(PICK, names[1:6]):
        c = cnt(n); pages[t] = f"{start}–{start + c - 1}" if c > 1 else f"{start}"; start += c
    pages_extra = {"תשובות": start, "הסברים": start + cnt("s-ans")}
    V.build("s0-plan", plan_page(pages).replace("</table>", f"</table><p>תשובות: מעמוד {pages_extra['תשובות']} · "
                                                        f"הסברים: מעמוד {pages_extra['הסברים']}</p>"))
    W = V.ROOT / "worksheets"
    files = [str(V.OUT / f"{names[0]}.pdf"), str(W / "00-cheat-sheet.pdf")] + [str(V.OUT / f"{n}.pdf") for n in names[1:]]
    subprocess.run(["pdfunite", *files, str(W / "packet-short.pdf")], check=True)
    stamp(W / "packet-short.pdf")
    print("packed short")


if __name__ == "__main__":
    main()
