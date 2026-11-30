"""Generate the Learn-mode lessons of a full exam from its verified questions.

Each lesson teaches the concept of one question (or of a case-study question) without its scenario:
- title and watch are written by hand in the exam's lessons.py (SPEC);
- body = the question's explanation, without the sentences that refer to the scenario, plus its takeaway;
- depth ("What GitHub Docs adds") = the GitHub Docs quotations and summaries of the question's evidence, which verify.py
  has already checked against the docs source, so a lesson adds no unchecked fact.
"""
import re

SCENARIO = re.compile(r"\b(Here|here|this incident|In this|this scenario|Repo1|Fabrikam|Northwind|Litware|the run history|Dev1|The log shows|the log shows|This plan|this plan|the team lead|ci\.yml|the regression|The agent used)\b")


def _body(q):
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z`*\"])", q["explanation"].strip())
    keep = [s for s in sents if not SCENARIO.search(s)]
    return " ".join(keep) + "\n\n**Remember:** " + q["takeaway"]


def _depth(q):
    lines, srcs = [], []
    for e in q["evidence"]:
        if "docs.github.com" not in e["source"] and "github.github.com" not in e["source"] and "cli.github.com" not in e["source"]:
            continue
        lines.append("- " + (e.get("quote") and "\"" + e["quote"] + "\"" or e["note"]))
        if e["source"] not in srcs: srcs.append(e["source"])
    return "\n".join(lines), srcs


def build(questions, spec, why, learn):
    """questions: top-level questions incl. the case. spec: {qid: (title, watch)}. why: {qid: (skill, clues)}.
    Returns (nuggets sorted by module and unit, link {qid: lesson id})."""
    flat = []
    for q in questions:
        flat += q["questions"] if q["type"] == "case" else [q]
    missing = [q["id"] for q in flat if q["id"] not in spec]
    if missing: raise SystemExit("lessons: no SPEC for " + ", ".join(missing))
    flat.sort(key=lambda q: (int(q["module"][1:]), int(q["unit"][1:])))
    count, nuggets, link = {}, [], {}
    for q in flat:
        mu = q["module"] + "-" + q["unit"]
        count[mu] = count.get(mu, 0) + 1
        nid = "%s-C%d" % (mu, count[mu])
        title, watch = spec[q["id"]]
        depth, srcs = _depth(q)
        n = {"id": nid, "module": q["module"], "unit": q["unit"], "domain": q["domain"], "skill": why[q["id"]][0],
             "status": "confirmed" if depth else "learn-only", "title": title, "body": _body(q), "watch": watch,
             "learn": learn(q["module"] + q["unit"]), "sources": srcs}
        if depth: n["depth"] = depth
        nuggets.append(n)
        link[q["id"]] = nid
    return nuggets, link


def attach(questions, link):
    for q in questions:
        for s in (q["questions"] if q["type"] == "case" else [q]):
            s["nugget"] = link[s["id"]]
