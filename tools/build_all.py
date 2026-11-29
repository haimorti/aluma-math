#!/usr/bin/env python3
"""בונה את כל הדפים ומאחד אותם לשתי חוברות הדפסה.
שימוש:  python3 tools/build_all.py
פלט:    worksheets/packet-student.pdf (מדריך, דף סיכום, דפי עבודה, מבחן דמה)
        worksheets/packet-answers.pdf (כל דפי התשובות והמחוון)"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worksheets"
BUILDERS = ["build_ws01", "build_ws01c", "build_ws02", "build_ws02b", "build_ws03", "build_ws04", "build_ws05", "build_guide", "build_mock", "build_mock_b"]
STUDENT = ["00-study-guide", "00-cheat-sheet", "01a-areas", "01c-missing-coords", "01b-graphs", "02-directed-numbers", "02b-rational-abs",
           "03-addition", "04-extended-coordinates", "05-angles", "06-mock-test", "06b-mock-angles"]
ANSWERS = ["01-answers", "01c-answers", "02-answers", "02b-answers", "03-answers", "04-answers", "05-answers", "06-mock-answers", "06b-mock-angles-answers"]

for b in BUILDERS:
    subprocess.run([sys.executable, str(ROOT / "tools" / f"{b}.py")], check=True, cwd=ROOT / "tools")
for name, parts in (("packet-student", STUDENT), ("packet-answers", ANSWERS)):
    subprocess.run(["pdfunite", *[str(W / f"{p}.pdf") for p in parts], str(W / f"{name}.pdf")], check=True)
    print("packed", W / f"{name}.pdf")
