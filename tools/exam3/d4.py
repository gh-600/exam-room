"""Domain 4 · Evaluation, error analysis and tuning (Learn module 5, units 5 and 6, with M1U3, M1U4 and M6U3). Seven standalone screens."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

Q("x3-d4-log-sdk", "single", "D4", "M5U6", "analyse", docs=["agent-env"],
  stem="GitHub Copilot cloud agent works on issues in a GitHub repository named Repo1, which contains an ASP.NET Core service that targets .NET 9. The sessions end without a successful build. Each session log contains the following lines.\n\n"
       "```text\n$ dotnet build\nerror NETSDK1045: The current .NET SDK does not support targeting .NET 9.0. Either target .NET 8.0 or lower, or use a version of the .NET SDK that supports .NET 9.0.\n```\n\n"
       "You need to fix the cause of the failures. What should you do?",
  options=[
      opt("a", "Add a sentence to the repository instructions that tells the agent to target .NET 8 when it builds the service.", "Incorrect. That changes the task instead of the environment. The service must keep targeting .NET 9."),
      opt("b", "Record in the description of each issue that the service targets .NET 9 and needs the matching SDK.", "Incorrect. The agent already uses the right target framework. More context does not install a missing SDK."),
      opt("c", "Add a step that installs the .NET 9 SDK to the `copilot-setup-steps` job in `copilot-setup-steps.yml`.", "Correct. The failure is in the tool configuration: the environment lacks the SDK, and a setup step installs it before the agent starts work."),
      opt("d", "Rerun the failed sessions, because the error is a transient failure of the agent environment.", "Incorrect. The error repeats in every session. It is deterministic, so a retry produces the same result."),
  ],
  answer=["c"],
  explanation="Agent behavior is improved in three areas: prompts and instructions, memory and state, and tool configuration. The log shows that the environment has an SDK that cannot build the target framework. That is neither a reasoning problem nor missing context, so the fix belongs in the tool configuration: install the right SDK deterministically in the agent's setup steps.",
  takeaway="Read the log, then pick the layer: wrong reasoning → instructions; missing context → memory and state; missing tool or permission → tool configuration.",
  evidence=[lq("How to improve agent behavior through prompts, memory, and tool configuration", "M5U6"),
            lq("Adjust workflows and execution behavior.", "M5U6"),
            dq("you can use a Copilot setup steps file to deterministically install tools or dependencies before", "agent-env"),
            dq("must contain a single `copilot-setup-steps` job.", "agent-env")]),

Q("x3-d4-permission-error", "single", "D4", "M5U6", "analyse", also_units=["M6U5"], docs=["rest-troubleshoot", "syntax", "github-token"],
  stem="A workflow in a private GitHub repository named Repo1 runs an agent that reviews pull requests. The workflow contains the following lines.\n\n"
       "```yaml\npermissions:\n  contents: read\n\njobs:\n  review:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v5\n      - run: ./scripts/agent-review.sh > review.md\n"
       "      - run: gh pr review \"$PR\" --comment --body-file review.md\n        env:\n          GH_TOKEN: ${{ github.token }}\n          PR: ${{ github.event.pull_request.html_url }}\n```\n\n"
       "The last step fails, and its log contains the following lines.\n\n```text\nResource not accessible by integration\nError: Process completed with exit code 1.\n```\n\n"
       "You need to fix the workflow. The token must have only the permissions that the workflow needs. What should you do?",
  options=[
      opt("a", "Add a `permissions` block with `contents: read` and `pull-requests: write` to the `review` job.", "Correct. Posting a review needs write access to pull requests. The job keeps read access to the contents, because the job block replaces the workflow default."),
      opt("b", "Change the permissions at the workflow level to `write-all`.", "Incorrect. The step would succeed, but every job would get write access to every scope."),
      opt("c", "Add `contents: write` to the permissions at the workflow level.", "Incorrect. Contents covers the files of the repository, not pull request reviews."),
      opt("d", "Replace `github.token` with a personal access token that is stored in a secret.", "Incorrect. The cause is the scope of the `GITHUB_TOKEN`. A personal token adds a broader, long-lived credential."),
  ],
  answer=["a"],
  explanation="\"Resource not accessible by integration\" means that the token, an installation token of a GitHub App such as the `GITHUB_TOKEN`, lacks a permission. The workflow grants only `contents: read`, so `pull-requests` is `none`. Least privilege adds the missing permission to the one job that needs it. Because a job-level `permissions` block sets every scope that it does not list to `none`, the block must also keep `contents: read` for the checkout.",
  takeaway="\"Resource not accessible by integration\" = missing token permission. Add the one scope to the one job, and restate what the job still needs.",
  evidence=[lq("Verify permissions and required checks", "M5U6"),
            lq("Only allow write where required, and document why. Default to read-only access and elevate permissions only when required.", "M6U5"),
            dq("then your token has insufficient permissions.", "rest-troubleshoot"),
            dq("fetches an installation access token for the job.", "github-token"),
            dq("If you specify the access for any of these permissions, all of those that are not specified are set to `none`.", "syntax")]),

Q("x3-d4-sarif", "dropdown", "D4", "M1U3", "apply", also_units=["M5U5"], docs=["upload-sarif", "codeql-403"],
  stem="Agents open pull requests in a GitHub repository named Repo1. A third-party static analysis tool runs in a workflow and writes its findings to a file named `results.sarif`. The findings must appear as code scanning results, so that reviewers can use them as a security signal.\n\n"
       "You need to complete the job. How should you complete the job?",
  template="jobs:\n  scan:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: read\n      [[perm]]: write\n    steps:\n      - uses: actions/checkout@v5\n"
           "      - run: ./tools/scanner --format sarif --output results.sarif\n      - uses: github/codeql-action/[[action]]@v4\n        with:\n          [[input]]: results.sarif\n",
  blanks={
      "perm": {"options": ["actions", "pull-requests", "security-events"], "answer": "security-events",
               "rationale": "Uploading code scanning results for a branch usually requires `security-events: write`."},
      "action": {"options": ["analyze", "init", "upload-sarif"], "answer": "upload-sarif",
                 "rationale": "`upload-sarif` uploads results that another tool produced. `init` and `analyze` run a CodeQL analysis."},
      "input": {"options": ["files", "path", "sarif_file"], "answer": "sarif_file",
                "rationale": "`sarif_file` is the input that names the SARIF file or directory to upload."},
  },
  explanation="Evaluation of agent work should rest on system signals, and security signals are among them. Results of any tool that writes SARIF can become code scanning results through the `upload-sarif` action of `github/codeql-action`. The job needs `security-events: write` to upload them, and the file is passed in `sarif_file`.",
  takeaway="Third-party scanner → `github/codeql-action/upload-sarif` with `sarif_file`, and `security-events: write` on the job.",
  evidence=[lq("Code scanning (including SARIF upload workflows)", "M1U3"),
            lq("Security signals (code scanning results, secret scanning alerts, dependency alerts)", "M1U3"),
            dq("Your workflow will need to use the `upload-sarif` action, which is part of the `github/codeql-action` repository.", "upload-sarif"),
            dq("`sarif_file`, which configures the file or directory of SARIF files to be uploaded.", "upload-sarif"),
            dq("results for a branch usually requires the `security-events: write` scope.", "codeql-403")]),

Q("x3-d4-check-mapping", "match", "D4", "M6U3", "apply", also_units=["M5U5"],
  stem="You are defining the required status checks for the pull requests that agents open in a GitHub repository named Repo1. Each required check must map to a governance goal.\n\n"
       "Which goal does each check serve?",
  choices=[{"id": "quality", "text": "Quality"}, {"id": "risk", "text": "Risk"}, {"id": "policy", "text": "Policy"}],
  targets=[
      {"id": "t1", "text": "Build the solution and run the unit tests", "answer": "quality",
       "rationale": "Build and unit tests are the quality checks."},
      {"id": "t2", "text": "Run code scanning on the changed code", "answer": "risk",
       "rationale": "Security scans address risk."},
      {"id": "t3", "text": "Validate each change to `.github/workflows/` or `infra/` against the rules of the platform team", "answer": "policy",
       "rationale": "Policy checks are the checks for changes to workflows and infrastructure."},
      {"id": "t4", "text": "Check new dependencies for known vulnerabilities", "answer": "risk",
       "rationale": "Dependency review is a security check, so it addresses risk."},
  ],
  explanation="Required checks turn evaluation into a gate, and each one should exist for a reason. Build and unit tests protect quality, security scans such as code scanning and dependency review address risk, and policy checks guard the changes to workflows and infrastructure. Mapping each check to a goal also shows when a goal has no check at all.",
  takeaway="Quality = build and tests. Risk = security scans and dependency review. Policy = checks for workflow and infrastructure changes.",
  evidence=[lq("Required checks should map to your governance goals:", "M6U3"),
            lq("build and unit tests (quality)", "M6U3"),
            lq("security scans (risk)", "M6U3"),
            lq("policy checks (for workflows/infra changes)", "M6U3"),
            lq("Dependency review checks", "M5U5")]),

Q("x3-d4-tuning-traceability", "single", "D4", "M5U6", "apply",
  stem="After analyzing several failed agent runs in a GitHub repository named Repo1, you decide to change the triggers of the agent's validation workflow and to clarify the repository instructions. Six months from now, auditors must be able to see why the behavior of the agent changed and which failures led to the change.\n\n"
       "You need to make the changes. What should you do?",
  options=[
      opt("a", "Commit both changes directly to `main`, with a commit message that summarizes the reasons for them.", "Incorrect. The changes are not reviewed, and nothing links them to the failed runs that motivated them."),
      opt("b", "Record the reasons on a wiki page, and edit the workflow and the instructions in the web editor.", "Incorrect. The reasons are separated from the changes, and the edits are not scoped or reviewed together."),
      opt("c", "Ask the agent in a session to remember the new rules, so that the change is stored in its memory.", "Incorrect. Memory is not a reviewable record of a configuration change, and the workflow triggers stay unchanged."),
      opt("d", "Open a scoped pull request with both changes, and reference the failed workflow runs and commits in it.", "Correct. The pull request records the change, the review and the evidence that led to it."),
  ],
  answer=["d"],
  explanation="Adjustments to agent behavior are changes like any other, and they must stay visible and traceable. Workflow files and instruction files live in the repository, so the change goes through a scoped, reviewable pull request that references the commits and workflow runs that motivated it. That record lets anyone review and audit the evolution of the agent over time.",
  takeaway="Tuning an agent = a scoped pull request that links the failed runs and commits behind the change.",
  evidence=[lq("Document changes in pull request updates", "M5U6"),
            lq("Reference related commits and workflow runs", "M5U6"),
            lq("Keep changes scoped and reviewable", "M5U6"),
            lq("This ensures that adjustments to agent behavior can be reviewed and audited over time.", "M5U6"),
            lq("Update workflow files in .github/workflows/", "M5U6"),
            lq("Update repository instruction files", "M5U6")]),

Q("x3-d4-eval-flow", "build", "D4", "M5U5", "apply", docs=["agent-risks"],
  stem="Your team defines the evaluation flow for the pull requests that GitHub Copilot cloud agent opens in a GitHub repository named Repo1. A ruleset for `main` requires status checks and one approving review.\n\n"
       "Which five actions should be performed in sequence?",
  items=[
      {"id": "issue", "text": "A maintainer writes the task and its success criteria in an issue."},
      {"id": "pr", "text": "The agent creates a branch and opens a pull request."},
      {"id": "run", "text": "Workflows run automatically for the pull request, and the required checks report their results."},
      {"id": "review", "text": "A reviewer reads the check results and approves the changes."},
      {"id": "merge", "text": "The pull request is merged into `main`."},
      {"id": "agentmerge", "text": "The agent merges the pull request after the required checks pass."},
      {"id": "push", "text": "The agent pushes the change to `main` so that the workflows start."},
  ],
  answer=["issue", "pr", "run", "review", "merge"],
  explanation="Evaluation starts before any code exists: the issue defines the task and the criteria for success. The agent then works on a branch and opens a pull request, the workflows produce the status checks, the required checks must pass, a reviewer approves, and only then is the pull request merged. The agent never merges, and it never pushes to `main`.",
  takeaway="Issue with criteria → branch and pull request → workflows and checks → approval → merge. The agent never merges.",
  evidence=[lq("An issue defines the task and success criteria", "M5U5"),
            lq("An agent creates a branch and opens a pull request", "M5U5"),
            lq("Workflows run automatically", "M5U5"),
            lq("Required checks must pass", "M5U5"),
            lq("A reviewer approves the changes", "M5U5"),
            lq("The pull request is merged", "M5U5"),
            dq("cannot mark its pull requests as \"Ready for review\" and cannot approve or merge a pull request.", "agent-risks")]),

Q("x3-d4-self-approval", "single", "D4", "M1U4", "analyse", also_units=["M1U5"], docs=["agent-risks", "review-output"],
  stem="A ruleset for `main` in a GitHub repository named Repo1 requires one approving review. A developer named Dev1 assigns an issue to GitHub Copilot cloud agent. Copilot opens a pull request and requests a review from Dev1. Dev1 marks the pull request as ready for review and approves it. All the required checks pass, but the pull request cannot be merged.\n\n"
       "You need to identify why the merge is blocked. What is the cause?",
  options=[
      opt("a", "Only a repository administrator can merge a pull request that Copilot opened.", "Incorrect. A pull request that Copilot opened is merged like any other once the rules are met."),
      opt("b", "The approval of the user who asked Copilot to create the pull request does not count toward the required approvals.", "Correct. Dev1 started the task, so another reviewer must approve before the pull request can be merged."),
      opt("c", "Copilot must approve its own pull request before an approval by a person can count.", "Incorrect. Copilot cannot approve or merge a pull request."),
      opt("d", "The ruleset requires two more approvals for every pull request that Copilot opens.", "Incorrect. The additional-approval rule adds one approval, and only when Copilot opens a pull request that is not attributed to a person."),
  ],
  answer=["b"],
  explanation="Required reviews exist so that someone other than the author accepts a change. When Dev1 asks Copilot to do the work, Dev1 is effectively the author, so GitHub does not count Dev1's approval. This keeps the \"Required approvals\" rule meaningful for agent work: a second person must approve.",
  takeaway="The person who asked Copilot for a pull request cannot provide its required approval. Plan for a second reviewer.",
  evidence=[lq("Prevents unreviewed merges and supports accountability", "M1U4"),
            lq("A pull request review model makes this explicit: the system can propose, but humans decide what is accepted.", "M1U5"),
            dq("to create a pull request from approving it.", "agent-risks"),
            dq("This maintains the expected controls in the \"Required approvals\" rule and branch protection.", "agent-risks"),
            dq("Another reviewer must approve the pull request before it can be merged.", "review-output"),
            dq("one more approval is required before it can be merged, as long as the repository already requires at least one approval.", "agent-risks")]),
]
