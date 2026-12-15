"""Assemble banks/exam5.json: the five most likely questions of each Learn module, 30 in all.
Usage: python3 build.py OUT.json   (reuses the exam 3 helpers: lib, why, lessongen)
Verify: GH600_LEARN_DIR=<empty dir> python3 ../exam3/verify.py OUT.json --drill, then python3 check_learn.py OUT.json"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "exam3"))
from lib import M, learn
import questions
import why as why_mod
import lessongen
from meta import WHY, SPEC

import importlib.util
spec = importlib.util.spec_from_file_location("exam3_build_parts", os.path.join(HERE, "..", "exam3", "build.py"))
src = open(spec.origin).read()
parts = {}
exec(src[src.index("UNIT_TITLES = {"):src.index("for mod in (d1, d2, d3, d4, d5, d6):\n    for q in mod.QUESTIONS: formalize(q)")], parts)
UNIT_TITLES, DOMAINS, formalize = parts["UNIT_TITLES"], parts["DOMAINS"], parts["formalize"]

QS = questions.QUESTIONS
for q in QS: formalize(q)

why_mod.LABEL["GUIDE"] = "Likely question in the exam guide"
why_mod.WHY.update(WHY)
for q in QS: q["whyExam"] = why_mod.why(q["id"], q["domain"])

NUGGETS, LINK = lessongen.build(QS, SPEC, why_mod.WHY, learn)
lessongen.attach(QS, LINK)

# Module order M1..M6, as the guides; Exam mode shuffles by default.
QS.sort(key=lambda q: q["module"])

bank = {
    "title": "GH-600 · Full exam 5 · The 5 most likely questions per module · %d questions and %d lessons" % (len(QS), len(NUGGETS)),
    "version": 1,
    "author": "Claude. Thirty questions, five per Learn module, each written from a likely question of the module's exam guide. "
              "GitHub Docs quotations checked against the GitHub Docs source of 15 December 2026; Microsoft Learn quotations reuse only "
              "passages that exams 1 to 4 had already checked against the Learn units. Where Learn and Docs disagree, the answer follows Docs. "
              "Not the live format: no case study, and the domains follow the modules rather than the official weights. Not reviewed by an independent expert.",
    "passingScore": 700,
    "durationMinutes": 70,
    "domains": DOMAINS,
    "modules": {k: {"title": v[1], "url": "https://learn.microsoft.com/en-us/training/modules/" + v[0] + "/", "units": UNIT_TITLES[k]} for k, v in M.items()},
    "nuggets": NUGGETS,
    "conflicts": [],
    "questions": QS,
}
out = sys.argv[1] if len(sys.argv) > 1 else "exam5.json"
json.dump(bank, open(out, "w"), ensure_ascii=False, indent=1)
print("written", out, len(QS), "questions,", len(NUGGETS), "lessons")
