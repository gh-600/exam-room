"""Domain 6 · Guardrails and accountability (Learn module 6). Six standalone screens."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

Q("x3-d6-drift", "single", "D6", "M6U3", "analyse", also_units=["M6U7"],
  stem="A ruleset for `main` in a GitHub repository named Repo1 required a status check named `security-scan`. Last month, a developer renamed the job in the workflow to `sec-scan`. Pull requests then waited for `security-scan` and could not be merged, so an administrator removed `security-scan` from the ruleset. Since then, pull requests from agents have been merged without a security scan.\n\n"
       "You need to close the gap and prevent it from recurring. What should you do?",
  options=[
      opt("a", "Add `security-scan` back to the required status checks of the ruleset.", "Incorrect. No job reports a check with that name anymore, so pull requests would wait again, and the scan would still not be enforced."),
      opt("b", "Ask the agents to run the security scan locally and to report the result in each pull request.", "Incorrect. A report in the pull request is not enforced. A control that the platform does not enforce is optional."),
      opt("c", "Schedule a quarterly audit of the rulesets and of the CODEOWNERS file of Repo1.", "Incorrect. A periodic audit is useful, but the gap stays open until the audit, and the cause is not addressed."),
      opt("d", "Require `sec-scan` in the ruleset, and route changes to workflow files through a required code owner review.", "Correct. The renamed check is enforced again, and future renames of required checks get a review by the owners of the workflows."),
  ],
  answer=["d"],
  explanation="This is governance drift: a required check was renamed, and the control was removed to unblock merges, so policy silently stopped applying. The fix restores the control under its new name and treats changes that can rename or remove required checks as high risk, which means a mandatory review by the owners of the workflow files.",
  takeaway="If checks drift, governance drifts. Re-require the renamed check, and gate changes to workflow files with code owner review.",
  evidence=[lq("Decision guidance: Treat renaming or removing required checks as high risk. If checks drift, governance drifts", "M6U3"),
            lq("Controls can degrade as checks are renamed or removed, review requirements are relaxed, CODEOWNERS become outdated, permissions expand, or secrets are moved into broader scopes.", "M6U7"),
            lq("If a control isn't enforced by the platform, it should be treated as optional.", "M6U3")]),

Q("x3-d6-ruleset-rules", "multiple", "D6", "M6U3", "apply", select=2, docs=["rules"],
  stem="You are creating a ruleset for the `main` branch of a GitHub repository named Repo1. Agents and developers have write access to Repo1.\n\n"
       "You need to ensure that users without bypass permission cannot rewrite the commit history of `main` and cannot delete `main`. Which two rules should the ruleset include? " + PART,
  options=[
      opt("a", "Require linear history", "Incorrect. It prevents merge commits. It does not stop a force push that rewrites history."),
      opt("b", "Block force pushes", "Correct. A force push can remove commits that others based their work on."),
      opt("c", "Require signed commits", "Incorrect. It requires verified signatures on new commits. It does not stop a rewrite or a deletion."),
      opt("d", "Restrict deletions", "Correct. Only users with bypass permissions can delete a branch that matches the ruleset."),
      opt("e", "Require status checks to pass before merging", "Incorrect. It gates merges. It does not protect history or the branch itself."),
  ],
  answer=["b", "d"],
  explanation="For a protected branch such as `main`, the governance baseline includes a pull request requirement, required checks, required reviews, restricted direct pushes, and blocked force pushes and branch deletion. History rewrites come from force pushes, and the loss of the branch comes from deletion, so the two matching rules are Block force pushes and Restrict deletions. Both are selected by default in a new ruleset, so they should not be cleared.",
  takeaway="Protect history and existence of `main`: Block force pushes + Restrict deletions (both on by default; keep them).",
  evidence=[lq("block force pushes and branch deletion", "M6U3"),
            dq("You can prevent users from force pushing to the targeted branches or tags. This rule is enabled by default.", "rules"),
            dq("If selected, only users with bypass permissions can delete branches or tags whose name matches the pattern you specify.", "rules"),
            dq("If someone force pushes to a branch or tag, commits that other collaborators have based their work on may be removed from the history of the branch or tag.", "rules")]),

Q("x3-d6-third-party", "multiple", "D6", "M6U5", "apply", select=2, docs=["actions-settings", "secure-use"],
  stem="Workflows that run agents in a GitHub repository named Repo1 use actions from many publishers. Some workflows reference actions by tags such as `@v2`. Repo1 is owned by an organization named Org1.\n\n"
       "You need to reduce the risk that a compromised third-party action runs in these workflows. The workflows must still be able to use `actions/checkout` and a short list of approved actions. Which two settings should you configure in the Actions settings of Repo1? " + PART,
  options=[
      opt("a", "Allow all actions and reusable workflows from any publisher", "Incorrect. Any action from any publisher could run."),
      opt("b", "**Allow Org1, and select non-Org1, actions and reusable workflows**, with the approved actions in the allow list", "Correct. Only actions inside Org1 and the actions that you list can run."),
      opt("c", "**Require actions to be pinned to a full-length commit SHA**", "Correct. A tag can be moved to malicious code. A full-length commit SHA cannot be changed without a SHA-1 collision."),
      opt("d", "Allow only actions and reusable workflows from Org1", "Incorrect. That blocks every action from outside Org1, including the actions authored by GitHub, such as `actions/checkout`."),
      opt("e", "Read-only default permissions for the `GITHUB_TOKEN`", "Incorrect. That limits what a compromised action can do with the token, but it does not control which actions run."),
  ],
  answer=["b", "c"],
  explanation="Least privilege includes the code that workflows run: minimize third-party actions and pin their versions. The selective policy limits which actions can run at all, and the pinning requirement makes every allowed reference immutable. A tag such as `@v2` can be moved by whoever controls the action's repository; a full-length commit SHA cannot.",
  takeaway="Third-party actions: allow only Org1 plus a selected list, and require pinning to a full-length commit SHA.",
  evidence=[lq("Minimize third-party actions and pin versions when possible", "M6U5"),
            dq("all actions must be pinned to a full-length commit SHA to be used.", "actions-settings"),
            dq("the policy blocks all access to actions authored by", "actions-settings"),
            dq("Pin references to actions to a commit SHA in your workflow files.", "secure-use")]),

Q("x3-d6-layered", "single", "D6", "M6U3", "apply", also_units=["M2U7"],
  stem="The governance document of a GitHub repository named Repo1 states that changes to `.github/workflows/` require a review by the platform team. Repo1 has no CODEOWNERS file, and the ruleset for `main` requires one approving review from any user with write access. A developer approved an agent's pull request that changed a workflow, and the pull request was merged.\n\n"
       "You need to enforce the rule of the governance document. What should you do?",
  options=[
      opt("a", "Add `/.github/workflows/ @platform-team` to CODEOWNERS, and require code owner review in the ruleset.", "Correct. The platform then enforces the rule: a change to a workflow cannot merge without an approval by the platform team."),
      opt("b", "Add the rule to the custom instructions of the agent, so that the agent does not change workflow files.", "Incorrect. Instructions are guidance. Nothing blocks the merge when the agent or a developer ignores them."),
      opt("c", "Add a reminder about the rule to the pull request template of Repo1.", "Incorrect. A template is advisory. It does not prevent a merge."),
      opt("d", "Review the audit log every week for merged changes to workflow files.", "Incorrect. That detects violations after the merge. It does not prevent them."),
  ],
  answer=["a"],
  explanation="A rule that exists only in a document is optional in practice. Governance works in layers: pre-action constraints such as permissions, in-action validation such as checks and required reviews, and post-action traceability such as logs and artifacts. Here the missing layer is in-action validation: CODEOWNERS routes the review, and the required code owner review in the ruleset turns the routing into a gate.",
  takeaway="If the platform doesn't enforce it, it's optional. Policy for a path = CODEOWNERS + required code owner review.",
  evidence=[lq("If a control isn't enforced by the platform, it should be treated as optional.", "M6U3"),
            lq("\"Controls in docs only\" is an anti-pattern. If the platform can't enforce it, it will be bypassed.", "M6U3"),
            lq("pre-action constraints (permissions)", "M6U3"),
            lq("in-action validation (checks)", "M6U3"),
            lq("post-action traceability (logs, artifacts)", "M6U3"),
            lq("Pre-action hooks Validate or block unsafe actions before execution", "M2U7"),
            lq("Decision guidance: Make sure \"require CODEOWNERS review\" is enabled, or CODEOWNERS becomes advisory only.", "M6U3")]),

Q("x3-d6-split-jobs", "single", "D6", "M6U5", "apply", also_units=["M6U7"], docs=["environments"],
  stem="A workflow in a GitHub repository named Repo1 has one job. The job runs an agent that analyzes the pull request, and then it deploys the service to production. The job references an environment named `production`, which stores a secret named `PROD_DB_PASSWORD` and has required reviewers.\n\n"
       "You need to ensure that the agent never runs with access to production secrets. What should you do?",
  options=[
      opt("a", "Add a second required reviewer to the `production` environment of Repo1.", "Incorrect. After the approval, the agent still runs in the job that can read the production secret."),
      opt("b", "Move `PROD_DB_PASSWORD` from the environment to the repository secrets.", "Incorrect. Every job in the repository could then read the secret, without an approval."),
      opt("c", "Split the work into an analysis job without an environment and a deploy job that references `production`.", "Correct. The agent runs in a job that has no access to the environment secrets. Only the deploy job, after approval, can read them."),
      opt("d", "Add an `if` condition so that the job runs only for pull requests that target `main`.", "Incorrect. The condition changes when the job runs. The agent still shares the job with the production secret."),
  ],
  answer=["c"],
  explanation="High-risk and low-risk work should not share permissions. Environment secrets are available only to jobs that reference the environment, so the job boundary is the isolation boundary. Splitting the analysis from the deployment keeps the agent in a low-privilege job, and the deploy job stays gated by the reviewers of `production`.",
  takeaway="Never run the agent in the job that holds production secrets. Separate jobs; only the deploy job references the environment.",
  evidence=[lq("Isolate workflows so high-risk jobs don't share permissions with low-risk jobs", "M6U5"),
            lq("Restrict secrets access using environments", "M6U5"),
            lq("Least-privilege execution means agents are given only the minimum permissions required to complete a specific task, and nothing more.", "M6U5"),
            lq("Excess permissions | token can write-all and read-all secrets | small mistake becomes major incident | least privilege + env scoping + job-level permissions", "M6U7"),
            dq("Secrets stored in an environment are only available to workflow jobs that reference the environment.", "environments")]),

Q("x3-d6-posthoc-statements", "statements", "D6", "M6U6", "understand", docs=["responsible-use", "agent-risks"],
  stem="GitHub Copilot cloud agent works on issues in a GitHub repository named Repo1. An auditor asks how the work of the agent can be traced and how its inputs are protected.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "Each commit of the agent is authored by Copilot, and the user who started the task is marked as a co-author.", "answer": "yes",
       "explanation": "That makes code generated by the agent easy to identify, together with the person who initiated the task."},
      {"id": "s2", "statement": "Each commit message of the agent includes a link to the session logs of the agent.", "answer": "yes",
       "explanation": "The link gives a permanent path from any agent-authored commit to the full session logs."},
      {"id": "s3", "statement": "Comments on the issue from users without write access to Repo1 are presented to the agent.", "answer": "no",
       "explanation": "Comments from users without write access are never presented to the agent."},
  ],
  explanation="Every meaningful action of an agent must leave evidence: commit history, workflow results, artifacts, approvals. Copilot cloud agent adds attribution to that history. Its commits name Copilot as the author and the initiating user as co-author, and every commit message links to the session logs, so a change can be traced to the person and to the reasoning behind it. Its inputs are limited to users with write access.",
  takeaway="Agent commits: author Copilot, co-author the initiator, link to the session logs. Only users with write access can steer the agent.",
  evidence=[lq("PR + commit history", "M6U6"),
            lq("A practical rule is: missing evidence = failure. If a system can't show what happened and why, it can't be safely operated at scale.", "M6U6"),
            dq("The cloud agent's commits are authored by Copilot, with the human who started the task marked as the co-author.", "responsible-use"),
            dq("Each commit message includes a link to the agent session logs.", "responsible-use"),
            dq("Comments from users without write access are never presented to the agent.", "agent-risks")]),
]
