"""Assemble banks/exam4.json: a full exam in the live format (42 standalone screens + a case study of 10 = 52 screens, 120 minutes),
built from the six Microsoft Learn modules for GH-600, with answers checked against GitHub Docs.
Usage: python3 build.py OUT.json   (reuses the exam 3 helpers: lib, why, lessongen)"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "exam3"))
from lib import M, learn
import qs_a, qs_b, case
import why as why_mod
import lessongen
from meta import WHY, SPEC

# Reuse the unit titles, contraction rules, domain names and Learn-versus-Docs notes of exam 3.
src = open(os.path.join(HERE, "..", "exam3", "build.py")).read()
parts = {}
exec(src[src.index("UNIT_TITLES = {"):src.index("for mod in (d1, d2, d3, d4, d5, d6):\n    for q in mod.QUESTIONS: formalize(q)")], parts)
UNIT_TITLES, DOMAINS, formalize = parts["UNIT_TITLES"], parts["DOMAINS"], parts["formalize"]
exec(src[src.index("CONFLICTS = ["):src.index("bank = {")], parts)
CONFLICTS = parts["CONFLICTS"]
UNIT_TITLES["M4"]["U8"] = "Exercise: Build an AI dream team with GitHub Copilot CLI custom agents"

STANDALONE = qs_a.QUESTIONS + qs_b.QUESTIONS
for q in STANDALONE: formalize(q)
formalize(case.CASE)

why_mod.WHY.update(WHY)
for q in STANDALONE: q["whyExam"] = why_mod.why(q["id"], q["domain"])
for s in case.CASE["questions"]: s["whyExam"] = why_mod.why(s["id"], s["domain"])

ALL = STANDALONE + [case.CASE]
NUGGETS, LINK = lessongen.build(ALL, SPEC, why_mod.WHY, learn)
lessongen.attach(ALL, LINK)

# Interleave the domains so that a fixed-order run does not group them; the case study closes the exam, as in the live format.
pools = {}
for q in STANDALONE: pools.setdefault(q["domain"], []).append(q)
order = []
keys = ["D2", "D1", "D5", "D4", "D6", "D3"]
while any(pools.get(k) for k in keys):
    for k in keys:
        if pools.get(k): order.append(pools[k].pop(0))
order.append(case.CASE)

bank = {
    "title": "GH-600 · Full exam 4 · 52 questions and %d lessons" % len(NUGGETS),
    "version": 1,
    "author": "Claude. Every question follows a unit of the six Microsoft Learn modules for GH-600 (both learning paths, including the Copilot CLI exercise of the multi-agent module); the case study covers the units that the standalone questions do not. Answers checked against the GitHub Docs source of 14 December 2026; where Learn and Docs disagree, the answer follows Docs and the notes say what Learn says. Live format: 42 standalone screens and one case study of 10. Not reviewed by an independent expert.",
    "passingScore": 700,
    "durationMinutes": 120,
    "domains": DOMAINS,
    "modules": {k: {"title": v[1], "url": "https://learn.microsoft.com/en-us/training/modules/" + v[0] + "/", "units": UNIT_TITLES[k]} for k, v in M.items()},
    "nuggets": NUGGETS,
    "conflicts": CONFLICTS,
    "questions": order,
}
out = sys.argv[1] if len(sys.argv) > 1 else "exam4.json"
json.dump(bank, open(out, "w"), ensure_ascii=False, indent=1)
print("written", out, len(order), "top-level questions,", len(NUGGETS), "lessons")
