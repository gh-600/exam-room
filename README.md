# GH-600 Exam Room

A browser-based exam simulator for GitHub exam GH-600 (Developing in Agentic AI Systems).
Original practice questions, checked against the GH-600 study guide and GitHub Docs. These are not real exam questions.

- `index.html`: the simulator (Exam, Practice and Learn modes). Works offline too.
- `questions.json`: the bank loaded by default (the 6-question sample, `banks/sample.json`).
- `banks/`: more banks; `banks/index.json` lists them in the app. Module banks with lessons for Learn mode will be added per module.
- `QUESTION-WRITING.md`: how lessons and questions are written. `SOURCES.md`: the source inventory.
- `banks/exam1.json`: full exam 1, 60 questions in Microsoft exam style across the six domains, with one case study, and 50 lessons for Learn mode (one per concept that the exam tests).
- `banks/exam2.json`: full exam 2, 60 new questions with a case study of ten questions and more YAML, JSON and command-line items. It now has 56 lessons for Learn mode.
- `guides/`: the exam-oriented guides in Spanish (index plus one per Learn module: likely topics, expected questions, code to complete, traps, Learn errors). The app shows them in **Study guide → Exam guides**.
- `banks/exam3.json`: full exam 3, 70 screens and 160 minutes: 52 questions in the format of the live exam (42 standalone screens and a case study of ten), written on the Learn sections that exams 1 and 2 did not use, plus a drill of 18 questions on the sections and GitHub Docs details that were still untested. The drill comes after the case study, so the live format is still there: set the number of questions to 41, clear *Shuffle question order* and set 120 minutes. It has 68 lessons for Learn mode.
- `banks/exam4.json`: full exam 4, 52 screens and 120 minutes in the live format (42 standalone screens and a case study of ten). Every question follows a unit of the six Learn modules, both learning paths, including the Copilot CLI exercise of the multi-agent module; the case study covers the units that the standalone questions do not use as their main unit. Answers follow GitHub Docs where Learn disagrees. It has 50 lessons for Learn mode. Its builder is `tools/exam4/` (it reuses the exam 3 helpers; verify it with `python3 tools/exam3/verify.py banks/exam4.json`).
- `banks/exam5.json`: full exam 5, 30 questions and 70 minutes: the five most likely questions of each Learn module, each written from a likely question of the module's exam guide in `guides/`. Not the live format (no case study, and the domains follow the modules rather than the official weights). GitHub Docs quotations are checked against the Docs source of 15 December 2026; Microsoft Learn quotations reuse only passages that exams 1 to 4 had already checked. It has 30 lessons for Learn mode. Its builder is `tools/exam5/` (verify it with `python3 tools/exam3/verify.py banks/exam5.json --drill` and `python3 tools/exam5/check_learn.py banks/exam5.json`).
- `banks/drill1.json`: drill 1, ten questions and ten lessons on the GitHub Docs pages that the study guide lists as documentation and that the three exams did not test: organization custom agents, custom agents in the Copilot SDK, the implementation planner profile and the guardrails tutorial for Copilot in the cloud. A drill, not a full exam: its domains are not weighted. Its builder is `tools/drill1/` (it reuses the exam 3 helpers; verify it with `python3 tools/exam3/verify.py banks/drill1.json --drill`).
- `tools/`: build scripts. `build_m3.py` regenerates the former Module 3 bank (`python3 tools/build_m3.py`) if it is needed again. `tools/exam1/` to `tools/exam4/`: the builders of the full exams and `verify.py`, their quality gate.

## Progress and history
- Every answer is saved at once, so an attempt survives closing the page. Several unfinished attempts can coexist, and the start page lists them with **Resume** and **Discard**.
- The clock runs only while the attempt is on screen. Closing the app, or leaving it for more than a minute, stops the clock at the moment of leaving.
- Every finished attempt goes to the history, with its score, time and results by domain. **Review** opens its results again, and **Copy history for Claude** exports the list.
- **Practise again**, on the results screen of any attempt (also one reopened from the history), runs only the mistakes, only the items marked for review, or both, in Practice mode with no time limit. These runs can be resumed but are not added to the history.
- On this site, all of it is stored in the browser (`localStorage`), on that device only. The copy that is published as a Claude artifact stores it in the viewer's Claude account, so an attempt can be continued on another device.

## Add a bank
1. Add `banks/<name>.json` (format: see "Question file format" at the bottom of the app).
2. Add an entry to `banks/index.json`.
3. Commit to `main`. GitHub Pages republishes automatically.
