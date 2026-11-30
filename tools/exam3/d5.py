"""Domain 5 · Multi-agent coordination (Learn module 4). Eight standalone screens."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

Q("x3-d5-scope-boundaries", "match", "D5", "M4U2", "apply",
  stem="A GitHub repository named Repo1 uses three agents: a dependency agent, a refactoring agent, and a security agent. You define a scope boundary for each agent.\n\n"
       "Which agent should own each task?",
  choices=[{"id": "dep", "text": "Dependency agent"}, {"id": "refactor", "text": "Refactoring agent"}, {"id": "sec", "text": "Security agent"}],
  targets=[
      {"id": "t1", "text": "Update a package version in `Directory.Packages.props` and `packages.lock.json`", "answer": "dep",
       "rationale": "Dependency manifests and lockfiles are the scope of the dependency agent, and no other agent should change them."},
      {"id": "t2", "text": "Extract a service class from a large controller in `src/Orders/`", "answer": "refactor",
       "rationale": "The refactoring agent may modify `src/`. Structural change without new behavior is its task."},
      {"id": "t3", "text": "Produce a report that references the code scanning results of a pull request", "answer": "sec",
       "rationale": "The security agent validates outcomes and produces reports that reference checks and scan results."},
      {"id": "t4", "text": "Fix a SQL injection flaw in `src/Orders/OrderRepository.cs`, in a task that explicitly asks for that fix", "answer": "sec",
       "rationale": "The security agent may change code when the task is explicitly to fix a security issue. A security fix is not a refactoring."},
  ],
  explanation="Overlapping responsibilities produce duplicated work, conflicting pull requests and unclear ownership. A stable design gives each agent a narrow role, limited by path and artifact type: the dependency agent owns manifests and lockfiles, the refactoring agent owns `src/` but never manifests, lockfiles or workflows, and the security agent validates and reports, and changes code only when the task is explicitly a security fix.",
  takeaway="Dependency agent = manifests and lockfiles. Refactoring agent = `src/`, never manifests, lockfiles or workflows. Security agent = validate and report; code only for an explicit security fix.",
  evidence=[lq("The dependency agent may modify dependency manifests and lockfiles.", "M4U2"),
            lq("The refactoring agent may modify `src/` but should not modify dependency manifests, lockfiles, or workflows.", "M4U2"),
            lq("The security agent may validate outcomes and produce reports that reference checks and scan results.", "M4U2"),
            lq("It may propose changes, but it should not broaden scope into refactoring unless the task is explicitly to fix a security issue in code.", "M4U2"),
            lq("If multiple agents act as general developers across the entire repository, including workflows and infrastructure, it leads to repeated collisions, inconsistent review of routing, and uncontrolled risk.", "M4U2")]),

Q("x3-d5-hidden-orchestration", "single", "D5", "M4U3", "apply", also_units=["M4U6"],
  stem="Three agents work on a GitHub repository named Repo1. A script on a virtual machine outside GitHub starts the agents one after another, and it passes the output of each agent to the next one through a shared folder on the virtual machine. When a sequence fails, reviewers cannot tell which agent failed or why.\n\n"
       "You need to make the coordination of the agents diagnosable. What should you do?",
  options=[
      opt("a", "Express the sequence as GitHub Actions workflows that react to events, and pass the outputs as workflow artifacts.", "Correct. The coordination then leaves evidence in workflow runs, checks and artifacts that reviewers can inspect."),
      opt("b", "Add detailed logging to the script, and store the log files in the shared folder on the virtual machine.", "Incorrect. The coordination stays outside GitHub, where reviewers do not see it."),
      opt("c", "Let the agents call each other directly through an API, so that the shared folder is no longer needed.", "Incorrect. Direct agent-to-agent communication is less reliable than shared, reviewable artifacts, and it leaves no evidence."),
      opt("d", "Run the three agents in one workflow job, so that they share one workspace on the same runner.", "Incorrect. A shared execution context makes failures harder to attribute, not easier."),
  ],
  answer=["a"],
  explanation="Hidden coordination makes failures impossible to diagnose. When orchestration is expressed through GitHub Actions events, with sequential steps triggered by the completion of earlier ones and outputs passed as artifacts, every step leaves a workflow run, a result and an artifact. Reviewers can then see which agent ran, what it produced and where the sequence stopped.",
  takeaway="Orchestrate with GitHub Actions events and shared artifacts. Coordination outside GitHub cannot be reviewed or diagnosed.",
  evidence=[lq("Orchestration should be expressed through GitHub Actions events and shared artifacts so the system remains observable.", "M4U3"),
            lq("If coordination happens outside GitHub and doesn't leave evidence in pull requests or workflow runs, reviewers lose the ability to understand why the system behaved the way it did.", "M4U3"),
            lq("This matters because hidden coordination makes failures impossible to diagnose.", "M4U3"),
            lq("In multi-agent systems, direct \"agent-to-agent communication\" is often less reliable than shared, reviewable artifacts.", "M4U3"),
            lq("When systems lack logs or artifacts, failures can't be diagnosed and trust can't be established.", "M4U6")]),

Q("x3-d5-thrash", "single", "D5", "M4U4", "analyse",
  stem="Two agents work on different issues in a GitHub repository named Repo1. Both agents push commits to a branch named `agent/work`, which has one open pull request. The run history of the CI workflow for that branch shows the following.\n\n"
       "```text\nRun  Commit author     Result\n41   dependency-agent  Failure\n42   refactor-agent    Canceled\n43   dependency-agent  Failure\n44   refactor-agent    Failure\n45   dependency-agent  Canceled\n```\n\n"
       "Each agent tries to fix failures that commits of the other agent caused.\n\n"
       "You need to stabilize the system and make the cause of each failure clear. What should you do?",
  options=[
      opt("a", "Add a concurrency group with `cancel-in-progress: true` to the CI workflow of Repo1.", "Incorrect. That cancels outdated runs, but the agents still share one branch and keep breaking each other's work."),
      opt("b", "Allow each agent to retry each failed run up to five times before it stops.", "Incorrect. More retries on a shared branch add more thrash."),
      opt("c", "Require linear history for `agent/work`, so that the commits of the agents do not interleave.", "Incorrect. Linear history prevents merge commits. The commits of both agents still land on the same branch."),
      opt("d", "Give each agent its own branch, such as `agent/dependency/<ticket>`, and its own pull request.", "Correct. Separate branches isolate the execution context, so each failure belongs to one agent and one change."),
  ],
  answer=["d"],
  explanation="The run history shows thrashing: two agents share one branch, every commit triggers a run, and each agent reacts to failures that the other caused. Isolation is not only about merge conflicts; it is what makes concurrency safe and attribution clear. A dedicated branch and pull request per agent bounds each change and makes each failure traceable to its author.",
  takeaway="Agents that share a branch thrash. One agent = one branch (`agent/<role>/<ticket>`) = one pull request.",
  evidence=[lq("When multiple agents share the same execution context-such as a branch, a workflow, or broad write permissions-failures become harder to diagnose and the system becomes more likely to thrash through repeated runs.", "M4U4"),
            lq("Isolation makes concurrency safe and attribution clear.", "M4U4"),
            lq("Each agent should open a PR from a dedicated branch such as:", "M4U4"),
            lq("If multiple agents share the same branch or workflow context, you can end up with interleaved commits, ambiguous ownership, and repeated failures.", "M4U4")]),

Q("x3-d5-rollback-readiness", "single", "D5", "M4U7", "apply", also_units=["M6U7"],
  stem="Three agents in a GitHub repository named Repo1 delivered a coordinated change as one pull request that updates dependencies, refactors code in `src/`, and updates the documentation. After the merge, a regression appears in the refactored code. Reverting the merge commit would also remove the dependency update, which fixes a vulnerability.\n\n"
       "You need to make future rollbacks safe. What should you do?",
  options=[
      opt("a", "Require two approving reviews for pull requests that combine the work of several agents.", "Incorrect. More approvals do not make a combined change easier to revert."),
      opt("b", "Gate the deployment of Repo1 with an environment that requires a reviewer.", "Incorrect. An approval gate controls when a change deploys. It does not make the change reversible in parts."),
      opt("c", "Have each agent deliver its work as a small, scoped pull request that can be reverted on its own.", "Correct. Small, scoped pull requests make rollback safe, because one change can be reverted without the others."),
      opt("d", "Add more tests to the required checks, so that regressions are detected before the merge.", "Incorrect. Better detection is useful, but some regressions still pass the checks, and the rollback problem remains."),
  ],
  answer=["c"],
  explanation="Reliable systems assume failure and define recovery paths in advance. Rollback readiness means that changes are designed to be reversible: each agent's work arrives as a small, scoped pull request, so a regression in one area can be reverted without losing an unrelated fix.",
  takeaway="Rollback readiness = small, scoped pull requests per agent, each revertible on its own.",
  evidence=[lq("Rollback readiness: prefer small, scoped PRs to make rollback safe; revert changes when risk increases.", "M4U7"),
            lq("design changes to be reversible", "M4U7"),
            lq("Rollback quickly using small PRs and safe revert paths", "M6U7")]),

Q("x3-d5-diagnose-evidence", "multiple", "D5", "M4U7", "apply", select=2,
  stem="Over the past week, a required check named `integration-tests` has blocked many of the pull requests that agents opened in a GitHub repository named Repo1.\n\n"
       "You need to find out how often the check failed and whether runs were canceled before they finished. Which two sources of evidence should you use? " + PART,
  options=[
      opt("a", "Required check results", "Correct. Required check results show what failed and how often."),
      opt("b", "Pull request timelines", "Incorrect. A timeline shows what changed and when. It does not show the pattern of failures across runs."),
      opt("c", "Workflow run history", "Correct. The run history shows patterns of failures and cancellations."),
      opt("d", "Repository custom instructions", "Incorrect. Instructions guide the agent. They record nothing about past runs."),
      opt("e", "The CODEOWNERS file", "Incorrect. CODEOWNERS routes reviews. It contains no evidence about check results."),
  ],
  answer=["a", "c"],
  explanation="A well-designed system can be debugged with GitHub-native evidence, and each source answers a different question. Pull request timelines show what changed and when, required check results show what failed and how often, workflow run history shows patterns of failures and cancellations, and artifacts explain the outcomes.",
  takeaway="What changed → PR timeline. What failed, how often → required check results. Failure and cancellation patterns → run history. Why → artifacts.",
  evidence=[lq("PR timelines (what changed and when),", "M4U7"),
            lq("required check results (what failed and how often),", "M4U7"),
            lq("workflow run history (patterns of failures and cancellations), and", "M4U7"),
            lq("artifacts (reports and logs explaining outcomes).", "M4U7")]),

Q("x3-d5-escalation-threshold", "single", "D5", "M4U7", "apply",
  stem="An agent in a GitHub repository named Repo1 revises its pull request branch each time the required check `build` fails. In one pull request, `build` failed eight times in a row with the same error, and nobody was notified.\n\n"
       "You need to prevent endless iteration and keep a human informed. What should you do?",
  options=[
      opt("a", "Let the agent iterate until `build` passes, and notify a maintainer when the pull request is ready.", "Incorrect. Iteration without a limit is the endless loop that the requirement must prevent."),
      opt("b", "Stop automated iteration when the same required check fails twice, and escalate with links and a summary.", "Correct. A bounded retry with an escalation threshold hands the problem to a human once automation is not converging."),
      opt("c", "Set `continue-on-error: true` on the step that runs `build`, so that the failure no longer blocks the agent.", "Incorrect. That hides the failure instead of handling it."),
      opt("d", "Add a concurrency group to the workflow, so that each new run cancels the run in progress.", "Incorrect. Concurrency controls overlapping runs. It does not limit how often the agent iterates."),
  ],
  answer=["b"],
  explanation="An agent may revise its branch to fix failures, but only within limits. A practical threshold is the second failure of the same required check: at that point, the agent stops and escalates to a human with links to the runs and a concise summary. Without the threshold, failures compound, workflows loop, and human intervention becomes reactive.",
  takeaway="Same required check fails twice → stop and escalate with links and a short summary.",
  evidence=[lq("Escalation threshold: if the same required check fails twice, stop automated iteration and escalate to a human with links and a concise summary.", "M4U7"),
            lq("Bounded retries: an agent can revise a PR branch to fix failures, but only within limits to prevent endless loops.", "M4U7"),
            lq("escalate when automation cannot converge", "M4U7")]),

Q("x3-d5-failure-statements", "statements", "D5", "M4U7", "understand",
  stem="You review coordination failures in a multi-agent system that works on a GitHub repository named Repo1.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "A pull request exists, but no workflow run or artifact provides evidence for it. This is a partial execution.", "answer": "yes",
       "explanation": "Partial execution means that the pull request exists while its evidence or validation is missing."},
      {"id": "s2", "statement": "Two pull requests from different agents change the same file and block each other from merging. This is a conflicting output.", "answer": "yes",
       "explanation": "Conflicting outputs are pull requests that compete and block each other."},
      {"id": "s3", "statement": "A workflow has waited three days for a required approval that never arrives. This is flapping.", "answer": "no",
       "explanation": "Approvals that never arrive are a stalled workflow. Flapping is a workflow that reruns repeatedly without converging."},
  ],
  explanation="Multi-agent failures are often coordination failures even when each agent is capable on its own. Recognizing the pattern tells you where to look: partial execution lacks evidence, a stalled workflow waits on failing checks or missing approvals, conflicting outputs block each other, and flapping reruns without convergence.",
  takeaway="Partial execution = PR without evidence. Stalled = checks keep failing or approvals never come. Conflicting = PRs block each other. Flapping = reruns without convergence.",
  evidence=[lq("partial execution (PR exists, but evidence or validation is missing),", "M4U7"),
            lq("stalled workflows (checks fail repeatedly or approvals never arrive),", "M4U7"),
            lq("conflicting outputs (PRs compete and block each other),", "M4U7"),
            lq("flapping (workflows rerun repeatedly with no convergence).", "M4U7")]),

Q("x3-d5-attribution", "dropdown", "D5", "M4U6", "apply", also_units=["M4U4"], docs=["gh-pr-create"],
  stem="Several agents open pull requests in a GitHub repository named Repo1. Reviewers cannot tell which agent produced a pull request, and the agents sometimes push to the same branch. A workflow step opens the pull request of the dependency agent, which works on the issue whose number is in `ISSUE`.\n\n"
       "You need to make each pull request attributable to its agent and isolated on a dedicated branch. How should you complete the job?",
  template="      - name: Open pull request\n        run: |\n          gh pr create \\\n            --base main \\\n            [[flag]] \"agent/dependency/${ISSUE}\" \\\n"
           "            --title \"[[title]]\" \\\n            --label \"[[label]]\" \\\n            --body-file plan.md\n        env:\n          GH_TOKEN: ${{ github.token }}\n          ISSUE: ${{ github.event.issue.number }}\n",
  blanks={
      "flag": {"options": ["--assignee", "--head", "--reviewer"], "answer": "--head",
               "rationale": "`--head` names the branch that contains the commits of the pull request: a dedicated branch per agent and ticket."},
      "title": {"options": ["Fix issue", "Update packages", "[agent: dependency] Update Serilog to 4.2.0"], "answer": "[agent: dependency] Update Serilog to 4.2.0",
                "rationale": "The title convention names the agent and the change, so reviewers see the author and the intent in the list of pull requests."},
      "label": {"options": ["agent: dependency", "dependencies", "enhancement"], "answer": "agent: dependency",
                "rationale": "A label per agent lets reviewers filter and route the pull requests of each agent."},
  },
  explanation="As the number of agents grows, traceability becomes a primary requirement: reviewers need to know which agent produced a change. Consistent attribution, such as a title prefix and a label per agent, answers that question in the pull request list. A dedicated branch per agent and ticket bounds the change and keeps the agents from interleaving commits.",
  takeaway="Attribution: `[agent: <role>]` in the title + an `agent: <role>` label. Isolation: `agent/<role>/<ticket>` as the head branch.",
  evidence=[lq("PR titles: `[agent: dependency] Update <package> to <version>`", "M4U6"),
            lq("labels: agent: dependency, agent: security, agent: refactor", "M4U6"),
            lq("Reviewers need to understand which agent produced a change, what decision was made, what evidence supports it, and what happened next.", "M4U6"),
            lq("agent/dependency/<ticket>", "M4U4"),
            dn("`gh pr create` takes `--head` for the branch that contains the commits of the pull request, `--title` for the title, and `--label` to add labels by name. `--assignee` assigns people, and `--reviewer` requests reviews.", "gh-pr-create")]),
]
