"""Full exam 4, domains D4 to D6 (19 screens)."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

# ======================= D4 · Perform evaluation, error analysis, and tuning (7)
Q("x4-d4-root-cause-match", "match", "D4", "M5U6", "analyse",
  stem="Agents in a GitHub repository named Repo1 failed three tasks. You review the evidence of each failure.\n\n"
       "Which root cause category should you assign to each failure?",
  choices=[{"id": "reason", "text": "Reasoning error"}, {"id": "tool", "text": "Tool misuse"}, {"id": "context", "text": "Context issue"}],
  targets=[
      {"id": "t1", "text": "The issue requires a 15 percent discount for loyalty members. The pull request applies 10 percent, and all the tests pass.", "answer": "reason",
       "rationale": "The agent ignored an acceptance criterion: an incorrect decision, not a tool problem."},
      {"id": "t2", "text": "The validation workflow triggers only on `push` to `main`, so it never ran on the agent's pull request.", "answer": "tool",
       "rationale": "A misconfigured workflow is incorrect use of workflows."},
      {"id": "t3", "text": "The agent rebuilt a feature that the team had removed, because it read the pull request description from before the last review.", "answer": "context",
       "rationale": "The agent acted on outdated pull request state."},
  ],
  explanation="Classifying the root cause tells you which layer to fix. Reasoning errors are wrong decisions, such as ignoring acceptance criteria. Tool misuse is incorrect use of workflows, commands or repository operations. Context issues come from missing, stale or conflicting information, such as outdated pull request state.",
  takeaway="Wrong decision → reasoning. Wrong workflow or command → tool misuse. Old or conflicting information → context.",
  evidence=[lq("Incorrect assumptions or decisions that lead to invalid changes.", "M5U6"),
            lq("Incorrect use of workflows, commands, or repository operations.", "M5U6"),
            lq("Missing, stale, or conflicting information that leads to incorrect behavior.", "M5U6"),
            lq("Using outdated pull request state", "M5U6")]),

Q("x4-d4-path-instructions", "dropdown", "D4", "M5U6", "apply", docs=["repo-instructions"],
  stem="Copilot cloud agent works in a GitHub repository named Repo1. In several pull requests, it used `decimal` for amounts in `src/Payments/`, although the team requires the `Money` type there. The rule applies only to that folder.\n\n"
       "You need to tune the agent so that it receives the rule whenever it works on files in `src/Payments/`. How should you complete the configuration?",
  template="# File: [[dir]]/payments.[[ext]]\n---\n[[key]]: \"src/Payments/**\"\n---\nUse the Money type for every amount. Never use decimal or double for currency.\n",
  blanks={
      "dir": {"options": [".github/agents", ".github/instructions", ".github/workflows"], "answer": ".github/instructions",
              "rationale": "Path-specific instructions live in or below `.github/instructions`. `.github/agents` holds agent profiles."},
      "ext": {"options": ["agent.md", "instructions.md", "prompt.md"], "answer": "instructions.md",
              "rationale": "The file name must end with `.instructions.md`."},
      "key": {"options": ["applyTo", "paths", "tools"], "answer": "applyTo",
              "rationale": "The frontmatter keyword `applyTo` takes the glob of the files that the instructions cover."},
  },
  explanation="When an agent repeats a wrong decision, the fix is in its instructions, and the narrower the better. Path-specific custom instructions reach the agent whenever it works on matching files: a `NAME.instructions.md` file in `.github/instructions` with an `applyTo` glob. On GitHub.com they are supported by Copilot cloud agent and Copilot code review.",
  takeaway="Rule for one folder → `.github/instructions/NAME.instructions.md` with `applyTo: \"folder/**\"`.",
  evidence=[lq("Improve clarity and specificity in prompts or repository instructions.", "M5U6"),
            dq("Create one or more `NAME.instructions.md` files, where `NAME` indicates the purpose of the instructions.", "repo-instructions"),
            dq("create a frontmatter block containing the `applyTo` keyword.", "repo-instructions"),
            dq("path-specific custom instructions are only supported for", "repo-instructions")]),

Q("x4-d4-quality-gate-sequence", "build", "D4", "M5U5", "apply", docs=["rules"],
  stem="Agents open pull requests in a GitHub repository named Repo1. Today, the team checks by hand whether each pull request meets the goal of its issue.\n\n"
       "You need to turn the evaluation into an enforced quality gate. Which four actions should you perform in sequence?",
  items=[
      {"id": "criteria", "text": "Write the acceptance criteria directly in the issue, and reference them in the pull request."},
      {"id": "workflow", "text": "Add a workflow that runs the tests on `pull_request` events."},
      {"id": "required", "text": "Select the workflow's check as a required status check in a ruleset for `main`."},
      {"id": "review", "text": "Review the check results in the pull request before merging."},
      {"id": "confidence", "text": "Ask the agent to report its confidence level in the pull request description."},
      {"id": "template", "text": "Add a checklist to the pull request template that reviewers tick by hand."},
  ],
  answer=["criteria", "workflow", "required", "review"],
  explanation="Evaluation starts with criteria and ends with enforcement. The criteria are written in the issue so that both the agent and the reviewer can verify completion; a workflow on `pull_request` produces the signal; a required status check makes the signal a gate; reviewers read the results before merging. Self-reported confidence and manual checklists do not enforce anything.",
  takeaway="Criteria in the issue → workflow on PR → required check → review results → merge.",
  evidence=[lq("Write acceptance criteria directly in the issue", "M5U5"),
            lq("Configure workflows to run on pull request or push events", "M5U5"),
            lq("Select specific checks to enforce", "M5U5"),
            lq("Review results in the pull request before merging", "M5U5")]),

Q("x4-d4-merge-protection", "multiple", "D4", "M5U5", "apply", select=2, docs=["merge-protection"],
  stem="CodeQL analyzes every pull request that agents open in a GitHub repository named Repo1. Alerts appear in the pull requests, but agents' pull requests with high-severity security alerts are still merged.\n\n"
       "You need to block merges into `main` when CodeQL finds a security alert of high or critical severity, without blocking on lower severities. Which two actions should you perform? " + PART,
  options=[
      opt("a", "In a ruleset for `main`, add the **Require code scanning results** rule with CodeQL as a required tool.", "Correct. The rule turns code scanning results into a merge gate."),
      opt("b", "Set the **Security alerts** threshold for CodeQL to **High or higher**.", "Correct. Critical and high alerts block; medium and low do not."),
      opt("c", "Set the **Security alerts** threshold for CodeQL to **All**.", "Incorrect. Every security alert would block, including low severity."),
      opt("d", "Add `continue-on-error: true` to the CodeQL analysis step.", "Incorrect. That hides analysis failures; it blocks nothing."),
      opt("e", "Ask reviewers to read the code scanning annotations before they approve.", "Incorrect. A reminder is not enforcement."),
  ],
  answer=["a", "b"],
  explanation="Automated scanning only becomes a quality gate when policy enforces it. The ruleset rule **Require code scanning results** names the required tools and two thresholds: one for alert severity and one for security severity. A pull request is then blocked when a required tool finds an alert at the configured level, when the analysis is still running, or when the tool is not configured.",
  takeaway="Scan results as a gate: ruleset → Require code scanning results → tool + Security alerts threshold.",
  evidence=[lq("Required checks ensure that certain conditions must be met before a pull request can be merged.", "M5U5"),
            dq("select **Require {% data variables.product.prodname_code_scanning %} results**", "merge-protection"),
            dq("Click **Security alerts** and select one of: **None**, **Critical**, **High or higher**, **Medium or higher**, or **All**.", "merge-protection")]),

Q("x4-d4-plan-vs-commits", "single", "D4", "M5U6", "analyse", also_units=["M5U3"],
  stem="An agent's pull request in a GitHub repository named Repo1 lists four steps in its plan. All the required checks pass. A reviewer suspects that the change is incomplete.\n\n"
       "You need to find out whether the agent completed the plan before you approve the pull request. What should you do first?",
  options=[
      opt("a", "Re-run the workflows on the pull request to confirm the results.", "Incorrect. A re-run tests the same commit and repeats the same evidence."),
      opt("b", "Increase the time limit of the agent's sessions and assign the task again.", "Incorrect. That assumes a cause before any evidence is read."),
      opt("c", "Approve the pull request, because every required check passes.", "Incorrect. Passing checks validate only what they test."),
      opt("d", "Compare the steps of the plan with the commits and the workflow logs of the pull request.", "Correct. The plan, commits and logs together show which steps were done."),
  ],
  answer=["d"],
  explanation="Failures are identified from GitHub evidence, not from the agent's summary or a green badge. A plan in the pull request is a reviewable statement of intent; the commits show what was done, and the workflow logs show what was validated. Comparing them reveals a skipped step, which the checks alone cannot show if no test covers it.",
  takeaway="Suspected incomplete work → compare plan, commits and logs before approving.",
  evidence=[lq("How to analyze agent failures using logs, plans, and artifacts", "M5U6"),
            lq("Using commits to represent incremental progress", "M5U3")]),

Q("x4-d4-tool-access", "single", "D4", "M5U6", "analyse", docs=["custom-agents"],
  stem="A custom agent named `migrator` in a GitHub repository named Repo1 has `tools: [\"read\", \"search\", \"execute\"]`. The agent must change source files and run the build. Its session logs show that it edits files by running `sed` and `echo` commands in the shell, and several edits corrupt the files.\n\n"
       "You need to refine the agent's tool access. What should you do?",
  options=[
      opt("a", "Remove `execute` from the tools, so that the agent cannot run shell commands.", "Incorrect. The agent must still run the build."),
      opt("b", "Omit the `tools` property, so that the agent has every tool.", "Incorrect. That grants far more than the task needs."),
      opt("c", "Add a retry step that runs the agent again when an edit corrupts a file.", "Incorrect. Retrying repeats the same misuse."),
      opt("d", "Add `edit` to the tools, so that the agent can change files with the editing tool.", "Correct. The agent uses the shell as a workaround because it lacks an editing tool."),
  ],
  answer=["d"],
  explanation="Tool misuse often has a configuration cause. Without the `edit` tool, the agent improvises file changes with shell commands, which is fragile. Refining tool access means giving the agent the right tool for the job and nothing beyond it, so the fix is to add `edit` while keeping `execute` for the build.",
  takeaway="Agent edits files through the shell → it is missing `edit`. Fix the tool list, not the retries.",
  evidence=[lq("Incorrect use of workflows, commands, or repository operations.", "M5U6"),
            dq("Allow LLM to edit. Exact arguments can vary.", "custom-agents"),
            dq("Execute a command in the appropriate shell for the operating system.", "custom-agents")]),

Q("x4-d4-criteria-location", "single", "D4", "M5U5", "understand", also_units=["M2U3"],
  stem="Agents and reviewers in a GitHub repository named Repo1 disagree about whether tasks are complete. The goals are described in a shared document outside GitHub, and each agent receives a summary in its prompt.\n\n"
       "You need both the agent and the reviewer to verify completion against the same criteria. Which location should you use for the success criteria?",
  options=[
      opt("a", "In the issue, referenced by the pull request and used as the basis for validation", "Correct. Both the agent and the reviewer read the same durable criteria."),
      opt("b", "In the agent's custom instructions, so that every task uses the same criteria", "Incorrect. Instructions are general rules, not the criteria of one task."),
      opt("c", "In the shared document, with a link in the agent's prompt", "Incorrect. The criteria stay outside the workflow that reviewers and checks use."),
      opt("d", "In the agent's final message, where it lists what it considers complete", "Incorrect. The agent would define its own success."),
  ],
  answer=["a"],
  explanation="Evaluation begins with clear success criteria, and in GitHub workflows they belong in the issue or pull request. Writing acceptance criteria in the issue, referencing them in the pull request and using them for validation lets the agent check its own work and lets reviewers verify completion against the same text.",
  takeaway="Success criteria live in the issue, are referenced in the PR, and drive validation.",
  evidence=[lq("In GitHub workflows, success criteria should be defined in the issue or pull request.", "M5U5"),
            lq("Clear criteria allow both the agent and the reviewer to verify completion.", "M5U5")]),

# ======================= D5 · Orchestrate multi-agent coordination (7)
Q("x4-d5-exercise-roles", "match", "D5", "M4U8", "understand", also_units=["M4U2"],
  stem="A GitHub repository named Repo1 contains four custom agents in `.github/agents/`. You coordinate them from Copilot CLI to build a small dashboard.\n\n"
       "Which agent should handle each responsibility?",
  choices=[{"id": "orch", "text": "Orchestrator"}, {"id": "plan", "text": "Planner"}, {"id": "design", "text": "Designer"},
           {"id": "code", "text": "Coder"}, {"id": "review", "text": "Reviewer"}],
  targets=[
      {"id": "t1", "text": "Coordinate the work of the other agents", "answer": "orch", "rationale": "The Orchestrator coordinates the specialists."},
      {"id": "t2", "text": "Break the project into implementation phases", "answer": "plan", "rationale": "The Planner produces the implementation plan."},
      {"id": "t3", "text": "Define the visual structure and the user experience", "answer": "design", "rationale": "The Designer defines structure and experience."},
      {"id": "t4", "text": "Implement the dashboard files", "answer": "code", "rationale": "The Coder writes the files."},
  ],
  explanation="A multi-agent system works when each agent has a clear role. In the Learn exercise, an Orchestrator coordinates specialist agents defined in `.github/agents/`: a Planner breaks the work into phases, a Designer defines the structure and experience, and a Coder implements. The Orchestrator delegates; it does not do the specialists' work.",
  takeaway="Orchestrator coordinates · Planner phases · Designer structure and UX · Coder implementation.",
  evidence=[lq("Orchestrator: Coordinates the work of other agents.", "M4U8"),
            lq("Planner: Breaks the project into implementation phases.", "M4U8"),
            lq("Designer: Defines the dashboard's visual structure and user experience.", "M4U8"),
            lq("Coder: Implements the dashboard files.", "M4U8")]),

Q("x4-d5-handoff-summary", "single", "D5", "M4U8", "apply", also_units=["M4U6"],
  stem="You coordinate a Planner, a Designer, and a Coder agent through an Orchestrator agent in Copilot CLI. The work is done, and the team will review it tomorrow.\n\n"
       "You need to leave a record of the decisions and handoffs between the agents. What should you do?",
  options=[
      opt("a", "Keep the terminal session open, so that the team can scroll through the conversation.", "Incorrect. A terminal session is not a durable record."),
      opt("b", "Ask the Orchestrator to summarize the coordinated handoff in a file under `docs/`, and commit it with the work.", "Correct. The summary of each agent's work and the validation becomes a reviewable artifact."),
      opt("c", "Commit the work with the message `Done`, because the code itself shows what each agent did.", "Incorrect. Code shows the result, not the decisions or the handoffs."),
      opt("d", "Delete the planning notes before committing, so that only the final code is reviewed.", "Incorrect. The notes are the evidence of how the work was coordinated."),
  ],
  answer=["b"],
  explanation="Every meaningful step should leave a durable trace in GitHub. In the Learn exercise, the Orchestrator summarizes the coordinated handoff, naming the work of the Planner, the Designer, the Coder and the validation steps, and the planning and handoff notes are kept under `docs/` and committed with the work.",
  takeaway="Multi-agent run → a committed handoff summary: who did what, and how it was validated.",
  evidence=[lq("The summary should identify the work completed by the Planner, Designer, Coder, and validation steps.", "M4U8"),
            lq("Planning and handoff notes under docs/.", "M4U8"),
            lq("A practical observability goal is that every meaningful step leaves a durable trace in GitHub:", "M4U6")]),

Q("x4-d5-semantic-conflict", "single", "D5", "M4U5", "analyse",
  stem="Two agents in a GitHub repository named Repo1 open separate pull requests. One renames a configuration key, and the other adds code that reads the old key. Each pull request passes its checks, both merge without conflicts, and `main` then fails at startup.\n\n"
       "You need to detect this type of conflict before it reaches `main`. What should you do?",
  options=[
      opt("a", "Add a required check that merges each pull request with the latest `main` and runs the tests on the result.", "Correct. Semantic conflicts appear only when the changes are combined."),
      opt("b", "Add CODEOWNERS for the configuration files, so that the right team reviews each pull request.", "Incorrect. Each pull request looks correct on its own."),
      opt("c", "Put both agents' workflows in one concurrency group.", "Incorrect. Serializing runs does not test the combined code."),
      opt("d", "Label each pull request with the agent that created it.", "Incorrect. Attribution does not detect the conflict."),
  ],
  answer=["a"],
  explanation="This is a semantic conflict: a clean merge with broken combined behavior. Textual conflicts are visible in the pull request, but semantic ones appear only when the changes run together. A merge validation step that combines the pull request with the latest `main` and runs the tests, configured as a required check, makes the conflict fail fast instead of depending on reviewers.",
  takeaway="Clean merge, broken result = semantic conflict → required check on the merged result.",
  evidence=[lq("Semantic conflicts (clean merge, broken combined behavior).", "M4U5"),
            lq("If this is a required check, conflicts become enforceable and don’t depend on reviewers noticing them manually.", "M4U5")]),

Q("x4-d5-escalation-report", "multiple", "D5", "M4U5", "apply", select=3, also_units=["M4U7"],
  stem="An agent in a GitHub repository named Repo1 has rebased its pull request twice, and it still conflicts with another agent's pull request. Your escalation rules say that the agent must stop and escalate to a human.\n\n"
       "You need to define what the escalation report contains. Which three items should you include? " + PART,
  options=[
      opt("a", "What conflicted", "Correct. The owner needs to know the conflict."),
      opt("b", "What the agent attempted", "Correct. It avoids repeating failed attempts."),
      opt("c", "Which options exist to resolve it", "Correct. It lets the human decide quickly."),
      opt("d", "The agent's confidence score for each option", "Incorrect. Confidence is not evidence."),
      opt("e", "The full transcript of the agent's session", "Incorrect. A short report is required; the log is linked, not pasted."),
  ],
  answer=["a", "b", "c"],
  explanation="Escalation stops automation before repeated failures create instability: for example, when a pull request still conflicts after two rebase attempts. The escalation is useful only if a human can act on it, so it includes a short report of what conflicted, what was attempted, and which options exist.",
  takeaway="Escalation report: what conflicted, what was tried, what the options are.",
  evidence=[lq("if a PR conflicts twice after rebasing attempts,", "M4U5"),
            lq("Escalation should include a short report: what conflicted, what was attempted, and which options exist.", "M4U5")]),

Q("x4-d5-duplicate-effort", "single", "D5", "M4U5", "evaluate",
  stem="Two agents in a GitHub repository named Repo1 opened pull requests that fix the same security alert in different ways. Both pull requests pass their checks. A team member proposes to merge whichever pull request is approved first.\n\n"
       "You need to resolve the conflict. What should you recommend?",
  options=[
      opt("a", "Merge whichever pull request is approved first, and close the other one without further review.", "Incorrect. Timing, not correctness, would decide."),
      opt("b", "Merge both pull requests one after the other, so that the alert is fixed twice.", "Incorrect. The fixes may contradict each other."),
      opt("c", "Have the owners of the affected code choose one fix, close the other pull request, and record the decision.", "Correct. Ownership arbitrates, and the decision is traceable."),
      opt("d", "Re-run the checks of both pull requests until one of them fails, and merge the other one.", "Incorrect. Both are valid; re-runs do not choose."),
  ],
  answer=["c"],
  explanation="Duplicate effort, two pull requests solving the same problem differently, is a conflict in its own right. Without arbitration rules, whichever pull request merges first wins, which rewards timing over correctness. Conflicts are resolved intentionally through ownership routing and explicit escalation, and the outcome is recorded.",
  takeaway="Two fixes for one problem → owners decide, close the other, record why. Never first-to-merge.",
  evidence=[lq("Duplicate effort (two PRs solving the same problem differently).", "M4U5"),
            lq("Without arbitration rules, whichever pull request merges first becomes the \"winner,\"", "M4U5"),
            lq("Conflicts must be detected early and resolved intentionally through ownership routing and explicit escalation.", "M4U5")]),

Q("x4-d5-failure-modes", "match", "D5", "M4U7", "analyse",
  stem="You review the workflow run history of agent pull requests in a GitHub repository named Repo1.\n\n"
       "Which failure mode does each observation indicate?",
  choices=[{"id": "partial", "text": "Partial execution"}, {"id": "stalled", "text": "Stalled workflow"},
           {"id": "conflict", "text": "Conflicting outputs"}, {"id": "flap", "text": "Flapping"}],
  targets=[
      {"id": "t1", "text": "A pull request is open, but no workflow run exists for its head commit.", "answer": "partial", "rationale": "The PR exists, but evidence and validation are missing."},
      {"id": "t2", "text": "The same required check has failed on every push for two days.", "answer": "stalled", "rationale": "Checks fail repeatedly, and the work does not progress."},
      {"id": "t3", "text": "Re-runs of the same check alternate between success and failure without any code change.", "answer": "flap", "rationale": "Repeated runs do not converge."},
      {"id": "t4", "text": "Two pull requests keep failing because each one breaks the other's changes.", "answer": "conflict", "rationale": "The pull requests compete and block each other."},
  ],
  explanation="Multi-agent failures are often coordination failures, and each mode leaves a different trace in GitHub. Missing evidence on a pull request is partial execution; repeated failures or approvals that never arrive are a stalled workflow; pull requests that block each other are conflicting outputs; reruns without convergence are flapping.",
  takeaway="No evidence → partial · same failure again → stalled · PRs block each other → conflicting · success/failure alternating → flapping.",
  evidence=[lq("partial execution (PR exists, but evidence or validation is missing),", "M4U7"),
            lq("stalled workflows (checks fail repeatedly or approvals never arrive),", "M4U7"),
            lq("conflicting outputs (PRs compete and block each other),", "M4U7"),
            lq("flapping (workflows rerun repeatedly with no convergence).", "M4U7")]),

Q("x4-d5-dedicated-workflow", "single", "D5", "M4U4", "apply",
  stem="Three agents in a GitHub repository named Repo1 run from one workflow file. The workflow has `contents: write` and `pull-requests: write` at the workflow level, because one agent needs them. When the workflow changes, all three agents are affected.\n\n"
       "You need to isolate the agents' execution. What should you do?",
  options=[
      opt("a", "Give each agent a dedicated workflow, or a dedicated job, with only the permissions that agent needs.", "Correct. Triggers, permissions and outputs become easy to reason about per agent."),
      opt("b", "Keep the shared workflow, and add a concurrency group so that only one agent runs at a time.", "Incorrect. Serializing runs does not reduce shared permissions."),
      opt("c", "Keep the shared workflow, and tell each agent in its instructions which permissions it may use.", "Incorrect. Instructions do not limit the token."),
      opt("d", "Move the permissions to a personal access token that all three agents share.", "Incorrect. That widens access and removes per-agent boundaries."),
  ],
  answer=["a"],
  explanation="Execution isolation means that each agent operates within its own controlled scope and does not share execution context such as branches, workflows or permissions. A dedicated workflow or job per agent, with distinct permissions, reduces accidental coupling when workflows evolve.",
  takeaway="One agent, one workflow or job, its own permissions.",
  evidence=[lq("Execution isolation is the practice of separating agent activity so that each agent operates within its own controlled scope.", "M4U4"),
            lq("Give each agent a dedicated workflow (or a dedicated job with distinct permissions) so triggers, permissions, and outputs are easy to reason about.", "M4U4")]),

# ======================= D6 · Implement guardrails and accountability (5)
Q("x4-d6-evidence-gate", "single", "D6", "M6U6", "apply",
  stem="Agent workflows in a GitHub repository named Repo1 should upload an execution report for every pull request. Some pull requests are merged without the report, and an audit cannot reconstruct what the agent did.\n\n"
       "You need to ensure that a pull request without its execution report cannot be merged. What should you do?",
  options=[
      opt("a", "Add a checkbox for the execution report to the pull request template.", "Incorrect. A checkbox can be ticked without the report."),
      opt("b", "Ask reviewers to download the report before they approve.", "Incorrect. A request is not enforcement."),
      opt("c", "Increase the artifact retention period of Repo1 to the maximum.", "Incorrect. Retention keeps reports that exist; it does not create them."),
      opt("d", "Add a job that fails when the report is missing, and make that job a required status check.", "Correct. Missing evidence becomes a failure that blocks the merge."),
  ],
  answer=["d"],
  explanation="Observability is a design requirement: every meaningful action must leave a trace that a reviewer can inspect. Learn's rule is explicit: treat missing evidence as a failure, because a change that cannot be audited should not be merged. A required check that fails when the report is missing enforces that rule.",
  takeaway="Missing evidence = failure → a required check that fails without the report.",
  evidence=[lq("A useful rule is that every meaningful action must leave a trace that a reviewer can inspect.", "M6U6"),
            lq("Treat missing evidence as a failure. If a change can't be audited, it shouldn't be merged.", "M6U6")]),

Q("x4-d6-observability-statements", "statements", "D6", "M6U6", "understand",
  stem="Your team designs the evidence that agent workflows leave in a GitHub repository named Repo1, including production deployments.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "For a production deployment, the approval record of the environment is part of the evidence.", "answer": "yes",
       "explanation": "The observability model includes the environment approval record for production."},
      {"id": "s2", "statement": "Uploaded artifacts can be deleted right after the merge, because the pull request history remains.", "answer": "no",
       "explanation": "Artifacts should be directly accessible and retained long enough for audits and incident response."},
      {"id": "s3", "statement": "A `plan.json` file is useful evidence because workflows can read it, not only people.", "answer": "yes",
       "explanation": "Learn lists `plan.json` as machine-readable evidence."},
  ],
  explanation="The observability model asks every meaningful action to produce pull request and commit history, workflow results, uploaded artifacts, approval and merge events, and the environment approval record for production. Evidence is useful only while it is available, so artifacts are retained for audits, and machine-readable evidence lets workflows check it automatically.",
  takeaway="Evidence: PR and commits, workflow results, artifacts (retained), approvals, environment approval record.",
  evidence=[lq("environment approval record (for production)", "M6U6"),
            lq("Decision guidance: Artifacts should be directly accessible and retained long enough for audits and incident response.", "M6U6"),
            lq("plan.json (machine-readable)", "M6U6")]),

Q("x4-d6-autonomy-match", "match", "D6", "M6U2", "apply",
  stem="You assign autonomy levels to the actions of an agent in a GitHub repository named Repo1.\n\n"
       "Which autonomy level should you assign to each action?",
  choices=[{"id": "read", "text": "Read-only autonomy"}, {"id": "propose", "text": "Propose-only autonomy"},
           {"id": "guard", "text": "Execute with guardrails"}, {"id": "human", "text": "Human-authorized execution"}],
  targets=[
      {"id": "t1", "text": "Summarize failing tests and recommend a fix", "answer": "read", "rationale": "Inspecting and recommending changes nothing."},
      {"id": "t2", "text": "Open a pull request that updates a dependency", "answer": "propose", "rationale": "Creating branches and pull requests without merging is propose-only."},
      {"id": "t3", "text": "Run the pre-approved workflow that deploys to staging", "answer": "guard", "rationale": "Pre-approved workflows within defined limits."},
      {"id": "t4", "text": "Rotate a secret used in production", "answer": "human", "rationale": "Secret access in production needs a human approval first."},
  ],
  explanation="Autonomy is right-sized to risk. Read-only agents inspect and recommend; propose-only agents create branches and pull requests but cannot merge or deploy; agents that execute with guardrails run pre-approved workflows such as tests and staging deployments; high-impact actions such as production deployment, workflow changes and secret access happen only after a human approves.",
  takeaway="Read-only → propose-only → execute with guardrails → human-authorized for production, workflows and secrets.",
  evidence=[lq("Read-only autonomy: Agent can inspect, summarize, classify, and recommend changes, but can't modify anything.", "M6U2"),
            lq("Propose-only autonomy: Agent can create branches and pull requests, but can't merge or deploy.", "M6U2"),
            lq("Execute with guardrails: Agent can run pre-approved workflows (tests, builds, staging deploys) within defined limits.", "M6U2"),
            lq("Human-authorized execution: Agent can perform high-impact actions only after a human approves (production deploy, workflow changes, secret access).", "M6U2")]),

Q("x4-d6-stale-approval", "single", "D6", "M6U3", "apply", docs=["rules"],
  stem="A ruleset for `main` in a GitHub repository named Repo1 requires one approving review. A reviewer approves an agent's pull request, and the agent then pushes more commits that change the diff. The pull request can still be merged with the earlier approval.\n\n"
       "You need to ensure that changes pushed after an approval are reviewed again before the merge. What should you configure in the ruleset?",
  options=[
      opt("a", "Dismiss stale pull request approvals when new commits are pushed", "Correct. An approval is dismissed when the diff changes after it was given."),
      opt("b", "Require review from Code Owners for the changed files", "Incorrect. A code owner's earlier approval would still stand."),
      opt("c", "Require status checks to pass before merging", "Incorrect. Checks run again, but the earlier approval still stands."),
      opt("d", "Require linear history on the `main` branch", "Incorrect. That controls merge commits, not approvals."),
  ],
  answer=["a"],
  explanation="Enforcement controls only protect what they cover. GitHub records the diff at the moment of approval, and with stale approvals dismissed, any push that changes the diff removes the approval, so the reviewed content is the content that merges. Without it, an approved pull request can gain unreviewed commits.",
  takeaway="Agent pushes after approval → dismiss stale approvals, so the approval matches what merges.",
  evidence=[lq("These controls ensure that agent actions are validated, reviewed, and blocked when they don't meet defined policies.", "M6U3"),
            dq("you can choose to dismiss stale pull request approvals when commits are pushed that affect the diff in the pull request.", "rules"),
            dq("records the state of the diff at the point when a pull request is approved.", "rules")]),

Q("x4-d6-velocity", "multiple", "D6", "M6U4", "evaluate", select=2,
  stem="An agent in a GitHub repository named Repo1 waits for a human approval before each of the following actions. Reviewers approve most requests without reading them, and delivery has slowed.\n\n"
       "You need to remove approvals that do not materially reduce risk. Which two approvals should you remove? " + PART,
  options=[
      opt("a", "Reading and searching the repository", "Correct. Low-risk actions such as reading and searching can be automated."),
      opt("b", "Running the unit tests in a workflow", "Correct. Routine validation does not need a human gate."),
      opt("c", "Deploying to the production environment", "Incorrect. Production deployment needs explicit approval."),
      opt("d", "Changing files in `.github/workflows/`", "Incorrect. Workflow changes are high risk by default."),
      opt("e", "Reading a production secret", "Incorrect. Secret access needs explicit approval."),
  ],
  answer=["a", "b"],
  explanation="Human judgment belongs where it reduces risk. Approving every step adds friction and trains reviewers to approve without reading, which weakens the approvals that matter. Low-risk actions such as reading, searching and routine checks are automated, while production deployments, workflow changes and secret access keep explicit approval.",
  takeaway="Automate reading, searching and routine checks; keep humans on production, workflows and secrets.",
  evidence=[lq("low-risk actions (reading, searching) can be automated", "M6U4"),
            lq("The goal isn't to slow down workflows, but to apply human oversight where it matters.", "M6U4")]),
]
