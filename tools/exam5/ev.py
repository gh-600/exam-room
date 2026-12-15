"""Reuse Microsoft Learn quotations that the earlier banks already verified verbatim against the Learn unit texts.

The Learn unit texts are not kept in this repository and could not be fetched again on 15 December 2026, so exam 5 quotes
Learn only through quotations that exams 1 to 4 and drill 1 checked. LQ(fragment, key) finds the full verified quotation
of unit `key` that contains `fragment`, and fails the build if there is none.
"""
import json, glob, os
from lib import lq, learn

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_VERIFIED = {}
for f in sorted(glob.glob(os.path.join(ROOT, "banks", "exam[1-4].json"))) + [os.path.join(ROOT, "banks", "drill1.json")]:
    b = json.load(open(f))
    for q in b["questions"]:
        for s in (q["questions"] if q["type"] == "case" else [q]):
            for e in s.get("evidence", []):
                if "quote" in e and "learn.microsoft.com" in e["source"]:
                    _VERIFIED.setdefault(e["source"], set()).add(e["quote"])


def LQ(fragment, key):
    hits = sorted(x for x in _VERIFIED.get(learn(key), ()) if fragment in x)
    if not hits:
        raise SystemExit("no verified Learn quotation of %s contains: %s" % (key, fragment))
    return lq(min(hits, key=len), key)


def verified_learn_quotes():
    return {src: set(v) for src, v in _VERIFIED.items()}
