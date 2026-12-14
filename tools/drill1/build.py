"""Assemble banks/drill1.json: ten questions on the study guide's GitHub Docs pages that exams 1 to 3 did not test.
Usage: python3 build.py OUT.json   (reuses the exam 3 helpers: lib, why, lessongen)"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "exam3"))
from lib import M, learn
import questions
import why as why_mod
import lessongen
from drill_meta import WHY, SPEC

# Reuse the module and unit titles, contraction rules and domain names of exam 3.
import importlib.util
spec = importlib.util.spec_from_file_location("exam3_build_parts", os.path.join(HERE, "..", "exam3", "build.py"))
src = open(spec.origin).read()
parts = {}
exec(src[src.index("UNIT_TITLES = {"):src.index("for mod in (d1, d2, d3, d4, d5, d6):\n    for q in mod.QUESTIONS: formalize(q)")], parts)
UNIT_TITLES, DOMAINS, formalize = parts["UNIT_TITLES"], parts["DOMAINS"], parts["formalize"]

QS = questions.QUESTIONS
for q in QS: formalize(q)

why_mod.WHY.update(WHY)
for q in QS: q["whyExam"] = why_mod.why(q["id"], q["domain"])

NUGGETS, LINK = lessongen.build(QS, SPEC, why_mod.WHY, learn)
lessongen.attach(QS, LINK)

# Interleave the domains so that a fixed-order run does not group them.
pools = {}
for q in QS: pools.setdefault(q["domain"], []).append(q)
order = []
keys = ["D2", "D1", "D5", "D4", "D6", "D3"]
while any(pools.get(k) for k in keys):
    for k in keys:
        if pools.get(k): order.append(pools[k].pop(0))

used = {(q["module"]) for q in QS}
bank = {
    "title": "GH-600 · Drill 1 · Study guide Docs pages · %d questions and %d lessons" % (len(order), len(NUGGETS)),
    "version": 1,
    "author": "Claude. Ten questions on the GitHub Docs pages that the GH-600 study guide lists as documentation and that exams 1 to 3 did not test. Answers checked against the GitHub Docs source of 14 December 2026. A drill, not a full exam: the domains are not weighted. Not reviewed by an independent expert.",
    "passingScore": 700,
    "durationMinutes": 25,
    "domains": DOMAINS,
    "modules": {k: {"title": v[1], "url": "https://learn.microsoft.com/en-us/training/modules/" + v[0] + "/", "units": UNIT_TITLES[k]} for k, v in M.items()},
    "nuggets": NUGGETS,
    "conflicts": [],
    "questions": order,
}
out = sys.argv[1] if len(sys.argv) > 1 else "drill1.json"
json.dump(bank, open(out, "w"), ensure_ascii=False, indent=1)
print("written", out, len(order), "questions,", len(NUGGETS), "lessons")
