"""Check that every Microsoft Learn quotation in a bank is one that an earlier bank already verified verbatim.
Usage: python3 check_learn.py BANK.json"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exam3"))
from ev import verified_learn_quotes
ok = verified_learn_quotes()
b = json.load(open(sys.argv[1]))
n, bad = 0, []
for q in b["questions"]:
    for e in q["evidence"]:
        if "quote" in e and "learn.microsoft.com" in e["source"]:
            n += 1
            if e["quote"] not in ok.get(e["source"], ()): bad.append(q["id"] + ": " + e["quote"][:70])
print("Learn quotations: %d, all previously verified: %s" % (n, not bad))
for x in bad: print(" -", x)
sys.exit(1 if bad else 0)
