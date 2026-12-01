"""Drill added to full exam 3 on 1 December 2026: 18 questions on the Learn sections that were still untested after
exams 1 to 3, and on GitHub Docs details that are likely in the exam (setting names, defaults, limits).
build.py adds each question to the pool of its domain."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

# ---------------- D1 (3)
Q("x3-d1-job-outputs", "dropdown", "D1", "M2U6", "apply", docs=["job-outputs", "syntax", "contexts", "workflow-commands"],
  stem="A workflow in a GitHub repository named Repo1 runs an agent in two jobs. The `plan` job runs a script that prints the risk level of the planned change as a single word: `low`, `medium`, or `high`. The `implement` job must run only after the `plan` job, and only when the risk level is `low`.\n\n"
       "You need to pass the risk level from the `plan` job to the `implement` job. How should you complete the workflow?",
  template="jobs:\n  plan:\n    runs-on: ubuntu-latest\n    outputs:\n      risk: ${{ steps.classify.outputs.risk }}\n    steps:\n      - uses: actions/checkout@v5\n      - id: classify\n        run: echo \"risk=$(./scripts/classify-risk.sh)\" >> \"$[[file]]\"\n\n"
           "  implement:\n    runs-on: ubuntu-latest\n    [[dep]]: plan\n    if: ${{ [[ctx]].plan.outputs.risk == 'low' }}\n    steps:\n      - uses: actions/checkout@v5\n      - run: ./scripts/implement.sh\n",
  blanks={
      "file": {"options": ["GITHUB_ENV", "GITHUB_OUTPUT", "GITHUB_STEP_SUMMARY"], "answer": "GITHUB_OUTPUT",
               "rationale": "Writing `name=value` to `GITHUB_OUTPUT` sets a step output, which the job maps to its `risk` output. `GITHUB_ENV` only reaches the later steps of the same job, and `GITHUB_STEP_SUMMARY` writes the job summary."},
      "dep": {"options": ["environment", "needs", "uses"], "answer": "needs",
              "rationale": "`needs` makes `implement` wait for `plan` and gives it access to the outputs of `plan`."},
      "ctx": {"options": ["jobs", "needs", "steps"], "answer": "needs",
              "rationale": "The `needs` context holds the outputs of the jobs that the current job depends on. `steps` covers only the steps of the current job, and `jobs` is available only in reusable workflows."},
  },
  explanation="When a later job must act on what an earlier job produced, the value is a workflow contract, not a log line. A step writes it to `GITHUB_OUTPUT`, the job publishes it in `outputs`, and the dependent job declares `needs` and reads `needs.<job_id>.outputs.<name>`. Environment variables configure runtime behavior but do not carry structured data across jobs.",
  takeaway="Step → `$GITHUB_OUTPUT`; job → `outputs:`; dependent job → `needs:` and `needs.<job>.outputs.<name>`.",
  evidence=[lq("Step outputs pass values between steps in the same job.", "M2U6"),
            lq("Job outputs pass values across jobs (through job dependencies).", "M2U6"),
            lq("Environment variables configure runtime behavior but shouldn't replace outputs for structured data flow.", "M2U6"),
            dq("Job outputs are available to all downstream jobs that depend on this job.", "syntax"),
            dq("To access the outputs in the dependent job, use the `needs.<job_id>.outputs.<output_name>` syntax.", "job-outputs"),
            dq("You can make an environment variable available to any subsequent steps in a workflow job", "workflow-commands"),
            dq("The `jobs` context is only available in reusable workflows", "contexts")]),

Q("x3-d1-system-of-record", "single", "D1", "M1U4", "apply",
  stem="Agents in a GitHub repository named Repo1 discuss their approach with developers in an external chat tool. Their changes reach Repo1 through pull requests, but auditors cannot reconstruct the intent behind a change, the evidence that validated it, or who decided to accept it.\n\n"
       "You need to make the behavior of the agents inspectable after the fact by using GitHub as the system of record. What should you do?",
  options=[
      opt("a", "Export the chat history of the external tool to a wiki page that the README of Repo1 links to.", "Incorrect. The record stays outside the artifacts through which the work is proposed and evaluated, and nothing ties it to a change."),
      opt("b", "Stream the audit log of the organization to a storage account, so that every agent action is kept.", "Incorrect. The audit log records events. It does not hold the intent of a change or the evidence that validated it."),
      opt("c", "Record intent in the issue and the pull request description, keep evidence in workflow runs and artifacts, and decide in reviews.", "Correct. Each question of the auditors maps to a GitHub artifact: intent, evidence and decision."),
      opt("d", "Ask the agents to store their decisions in Copilot Memory, so that later sessions can recall them.", "Incorrect. Memory supports later sessions. It is not a reviewable record of why a change was accepted."),
  ],
  answer=["c"],
  explanation="GitHub is the system of record because it stores the artifacts through which work is proposed and evaluated: issues and discussions hold context and intent, workflow runs and artifacts hold evidence, and review history holds decisions. In an agentic workflow, the same artifacts make agent behavior inspectable after the fact, so the work has to happen there.",
  takeaway="System of record: intent → issue and PR description; evidence → workflow runs and artifacts; decision → review history.",
  evidence=[lq("Issues and discussions (context and intent)", "M1U4"),
            lq("Workflow runs and artifacts (evidence)", "M1U4"),
            lq("Review history (decisions)", "M1U4"),
            lq("In an agentic workflow, these artifacts do double duty: they support development and make agent behavior inspectable after the fact.", "M1U4")]),

Q("x3-d1-control-plane-config", "single", "D1", "M1U4", "analyse", also_units=["M6U3"], docs=["about-rulesets"],
  stem="A GitHub repository named Repo1 has a ruleset for `main` that requires a pull request, a review from code owners, and a status check named `build`. Your team creates a repository named Repo2 in the same organization, which is on GitHub Enterprise Cloud, and copies the `.github` folder of Repo1 into it, including CODEOWNERS, the workflows, and the pull request template. In Repo2, pull requests from agents are merged without any review.\n\n"
       "You need to apply the same controls to both repositories. What should you do?",
  options=[
      opt("a", "Create an organization ruleset that targets both repositories and requires a pull request, code owner review, and `build`.", "Correct. The controls are settings, not files. One organization ruleset enforces them in both repositories."),
      opt("b", "Also copy the CODEOWNERS file to the root of Repo2, so that GitHub finds it in more than one location.", "Incorrect. GitHub already finds the file in `.github/`. Without a rule that requires code owner review, CODEOWNERS only requests reviews."),
      opt("c", "Add a sentence to the custom instructions of Repo2 that agent pull requests need a review by code owners.", "Incorrect. An instruction is guidance for the agent. It does not block a merge."),
      opt("d", "Add `continue-on-error: false` to every job of the workflows in Repo2, so that a failing `build` blocks merges.", "Incorrect. A failing job does not block a merge unless a rule requires the check."),
  ],
  answer=["a"],
  explanation="GitHub is a control plane only when it is configured by policy. Copying files copies CODEOWNERS, workflows and templates, but the enforcement points (required pull requests, required reviews, required checks) live in rulesets, which are settings of the repository or the organization. Without them, CODEOWNERS only routes reviews and checks only report.",
  takeaway="Files are not controls. Rulesets are settings: copy the files, then apply a ruleset (organization rulesets cover several repositories).",
  evidence=[lq("GitHub is the control plane because (when configured by policy) it provides enforcement points that shape what agent contributions can and can't do.", "M1U4"),
            lq("If a control isn't enforced by the platform, it should be treated as optional.", "M6U3"),
            dq("organization level to target multiple repositories in your organization.", "about-rulesets")]),

# ---------------- D2 (4)
Q("x3-d2-mcp-local", "dropdown", "D2", "M3U3", "apply", docs=["mcp-config"],
  stem="GitHub Copilot cloud agent in a GitHub repository named Repo1 must use a local MCP server named `sentry` that runs with `npx`. The server needs an access token, which is stored as an Agents secret named `COPILOT_MCP_SENTRY_TOKEN`. The agent must be able to call only the `get_issue_details` tool of the server.\n\n"
       "You need to complete the MCP configuration of Repo1. How should you complete the configuration?",
  template="{\n  \"mcpServers\": {\n    \"sentry\": {\n      \"type\": \"[[type]]\",\n      \"command\": \"npx\",\n      \"args\": [\"@sentry/mcp-server@latest\"],\n      \"tools\": [[tools]],\n      \"env\": {\n        \"SENTRY_ACCESS_TOKEN\": \"[[secret]]\"\n      }\n    }\n  }\n}\n",
  blanks={
      "type": {"options": ["http", "local", "sse"], "answer": "local",
               "rationale": "A server that the agent starts with a command is `local` (or `stdio`). `http` and `sse` are for remote servers with a `url`."},
      "tools": {"options": ["[\"*\"]", "[\"get_issue_details\"]", "[]"], "answer": "[\"get_issue_details\"]",
                "rationale": "`tools` is required and lists the tools that the agent may call. `[\"*\"]` enables all of them."},
      "secret": {"options": ["$COPILOT_MCP_SENTRY_TOKEN", "$SENTRY_TOKEN", "COPILOT_MCP_SENTRY_TOKEN"], "answer": "$COPILOT_MCP_SENTRY_TOKEN",
                 "rationale": "A substitution reference starts with `$`, and the name must start with `COPILOT_MCP_`. Without `$`, the value is passed as a literal string."},
  },
  explanation="The repository MCP configuration for the cloud agent requires `tools` and `type` for every server. A local server adds `command`, `args` and optionally `env`. Each `env` value is either a literal string or a substitution reference such as `$COPILOT_MCP_API_KEY` to a secret or variable in the Copilot environment, and referenced names must start with `COPILOT_MCP_`.",
  takeaway="Local MCP server: `type: local`, `tools` as an allowlist, secrets as `$COPILOT_MCP_…` in `env`.",
  evidence=[lq("Allow list decides which servers are permitted", "M3U3"),
            dq("The tools from the MCP server to enable.", "mcp-config"),
            dq("accepts `\"local\"`, `\"stdio\"`, `\"http\"`, or `\"sse\"`.", "mcp-config"),
            dq("A substitution reference to a secret or variable in your", "mcp-config"),
            dq("Referenced names must start with `COPILOT_MCP_`.", "mcp-config")]),

Q("x3-d2-cli-ci-auth", "single", "D2", "M3U4", "apply", docs=["cli-in-actions"],
  stem="A workflow in a GitHub repository named Repo1 runs Copilot CLI in programmatic mode to review each pull request. The job authenticates with the `GITHUB_TOKEN`, and its only permission is `contents: read`. The Copilot policies of the organization allow this use. The step fails, because the CLI cannot make Copilot requests.\n\n"
       "You need to fix the workflow. The solution must not add a long-lived credential. What should you do?",
  options=[
      opt("a", "Store a personal access token with the Copilot Requests permission in a secret, and pass it in `COPILOT_GITHUB_TOKEN`.", "Incorrect. That works, but a personal access token is the long-lived credential that the requirement excludes."),
      opt("b", "Add `contents: write` to the permissions of the job.", "Incorrect. Contents covers the files of the repository, not Copilot requests."),
      opt("c", "Add `id-token: write` to the permissions of the job.", "Incorrect. That lets the job request an OIDC token for a cloud provider."),
      opt("d", "Add `copilot-requests: write` to the permissions of the job.", "Correct. The workflow needs this permission to make Copilot requests with the `GITHUB_TOKEN`."),
  ],
  answer=["d"],
  explanation="Copilot CLI can authenticate in GitHub Actions with the `GITHUB_TOKEN`, so no secret is needed, but the token must carry the `copilot-requests: write` permission. Because a `permissions` block sets every scope it does not list to `none`, a job that declares only `contents: read` has no Copilot permission.",
  takeaway="Copilot CLI in Actions with the `GITHUB_TOKEN`: add `copilot-requests: write`. No personal token needed.",
  evidence=[lq("Permissions should always be explicitly defined and minimized.", "M3U4"),
            dq("The `copilot-requests: write` permission is required for the workflow to make", "cli-in-actions"),
            dq("handles authentication automatically. No additional secrets are needed.", "cli-in-actions")]),

Q("x3-d2-environment-protections", "multiple", "D2", "M3U5", "apply", select=2, docs=["environments"],
  stem="A workflow in a GitHub repository named Repo1 deploys the changes that agents propose to an environment named `staging`. Repo1 belongs to an organization on GitHub Enterprise Cloud. Deployments to `staging` must come only from the `main` branch, and each deployment job must wait for an approval from the QA team.\n\n"
       "You need to configure `staging`. Which two protection settings should you configure? " + PART,
  options=[
      opt("a", "Required reviewers, with the QA team as a reviewer", "Correct. A job that references the environment waits until a reviewer approves it."),
      opt("b", "A wait timer of 60 minutes", "Incorrect. A wait timer delays the job. It does not ask anyone to approve it."),
      opt("c", "Deployment branches and tags, limited to `main`", "Correct. Only runs whose `GITHUB_REF` matches the pattern can deploy to the environment."),
      opt("d", "Prevent self-review", "Incorrect. It stops the person who starts a deployment from approving it. It adds no reviewer and restricts no branch."),
      opt("e", "An environment secret named `QA_APPROVAL`", "Incorrect. A secret holds data. It does not gate a job."),
  ],
  answer=["a", "c"],
  explanation="When agent changes reach deployments, environments add safeguards: they can require approvals before jobs continue, restrict access to secrets, and control deployment targets. Required reviewers implement the approval, and deployment branches and tags restrict which refs can deploy.",
  takeaway="Environment = approvals (required reviewers) + where from (deployment branches and tags) + secrets only after approval.",
  evidence=[lq("Require approvals before jobs continue", "M3U5"),
            lq("Control deployment targets", "M3U5"),
            dq("You can list up to six users or teams as reviewers.", "environments"),
            dq("Only branches and tags that match your specified name patterns can deploy to the environment.", "environments")]),

Q("x3-d2-token-pr-trigger", "single", "D2", "M3U5", "apply", docs=["github-token"],
  stem="A scheduled workflow in a GitHub repository named Repo1 runs an agent that updates dependencies and opens a pull request by using the `GITHUB_TOKEN`. The CI workflow of Repo1 runs on `pull_request`. On the new pull requests, the CI runs wait until a maintainer selects **Approve workflows to run**.\n\n"
       "You need to ensure that CI starts automatically on these pull requests, without a person and without a personal account. What should you do?",
  options=[
      opt("a", "Add `actions: write` to the permissions of the scheduled workflow.", "Incorrect. The permission does not change how events caused by the `GITHUB_TOKEN` are handled."),
      opt("b", "Create the pull request with an installation access token of a GitHub App.", "Correct. Runs caused by a GitHub App token are not subject to the `GITHUB_TOKEN` restriction, and the token is not tied to a person."),
      opt("c", "Change the trigger of the CI workflow from `pull_request` to `pull_request_target`.", "Incorrect. Events caused by the `GITHUB_TOKEN` still do not start runs, and `pull_request_target` runs with the privileges of the base branch."),
      opt("d", "Open the pull request as a draft, so that CI starts when the agent marks it as ready.", "Incorrect. Marking it ready with the same token is again an event of the `GITHUB_TOKEN`."),
  ],
  answer=["b"],
  explanation="Events that the `GITHUB_TOKEN` causes do not create new workflow runs, which prevents recursive automation. On GitHub.com, a pull request that a workflow creates or updates with the `GITHUB_TOKEN` gets runs in an approval-required state instead. To let those runs start on their own, the workflow uses a GitHub App installation access token. A personal access token also works, but it acts as a person.",
  takeaway="CI must start on a pull request that automation opens → open it with a GitHub App token, not the `GITHUB_TOKEN`.",
  evidence=[lq("Most actions performed with this token don't trigger extra workflow runs, which helps prevent unintended loops or repeated execution.", "M3U5"),
            lq("Other authentication methods, such as GitHub App tokens or personal access tokens (PATs), can trigger extra workflow runs depending on configuration.", "M3U5"),
            dq("the resulting `pull_request` event creates workflow runs in an **approval-required** state.", "github-token"),
            dn("GitHub Docs: if workflow runs from workflow-created pull requests must execute without approval, use a GitHub App installation access token or a personal access token instead of the `GITHUB_TOKEN`.", "github-token")]),

# ---------------- D3 (2)
Q("x3-d3-memory-governance", "statements", "D3", "M5U2", "understand", docs=["memory"],
  stem="Copilot Memory is enabled for a GitHub repository named Repo1, which belongs to an organization named Org1. Copilot has stored repository-level facts for Repo1 and user-level preferences for several developers.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "A user with write access to Repo1 who is allowed to use repository memories can delete its repository facts.", "answer": "yes",
       "explanation": "Repository facts are deleted in the repository settings by users with write access who are eligible to use repository memories."},
      {"id": "s2", "statement": "When a developer forks Repo1, the repository facts of Repo1 are copied to the fork.", "answer": "no",
       "explanation": "Forking a repository does not copy its stored memories. The developer's own user-level preferences can still apply in the fork."},
      {"id": "s3", "statement": "Owners of Org1 can export or delete the user-level preferences that Copilot stored for their members.", "answer": "yes",
       "explanation": "Organization and enterprise owners can export or delete members' user-level preferences, in bulk or per user."},
  ],
  explanation="Memory must be governed like any other stored state: someone must be able to remove what is outdated. Repository facts belong to one repository and are managed by users with write access; they do not travel to forks. User-level preferences belong to a person, but on organization plans the owners can export or delete them.",
  takeaway="Repository facts: write access deletes them, forks don't copy them. User preferences: organization owners can export or delete them.",
  evidence=[lq("Outdated or unnecessary artifacts should be removed to reduce clutter and avoid stale context.", "M5U2"),
            dq("Users with write access who are eligible to use repository memories", "memory"),
            dq("Forking a repository does not copy its stored memories to the fork.", "memory"),
            dq("Organization and enterprise owners can export or delete user-level preferences for their members, either in bulk or per user.", "memory")]),

Q("x3-d3-resume-session", "single", "D3", "M5U3", "apply", docs=["copilot-on-github", "review-output", "agent-env"],
  stem="GitHub Copilot cloud agent works on a large issue in a GitHub repository named Repo1. The session runs on GitHub Actions and stops at its time limit before the task is complete. The draft pull request contains the commits so far, and its description holds the plan with the completed steps checked.\n\n"
       "You need to ensure that the agent finishes the task without repeating the completed steps. What should you do?",
  options=[
      opt("a", "Mention `@copilot` in a comment on the pull request, and ask it to continue with the unchecked steps of the plan.", "Correct. Copilot works on the same branch, and the pull request holds the plan and the progress."),
      opt("b", "Close the pull request, and assign the issue to Copilot again so that it starts with a fresh time budget.", "Incorrect. A new session starts from the issue and repeats the work on a new branch."),
      opt("c", "Set `timeout-minutes` of the `copilot-setup-steps` job to 120, and restart the session.", "Incorrect. That job accepts at most 59 minutes, and the session limit cannot be extended."),
      opt("d", "Copy the session log into a new issue, and assign that issue to Copilot.", "Incorrect. Copied context is not durable state, and the new task starts on a new branch."),
  ],
  answer=["a"],
  explanation="A session that runs on GitHub Actions has a hard limit of 59 minutes. Work survives the limit because the state lives in durable artifacts: the branch holds the commits and the pull request holds the plan and its progress. Asking Copilot to continue on the same pull request resumes from that state, so progress continues without duplication.",
  takeaway="Session stopped mid-task → continue on the same pull request with `@copilot`; the branch and the PR plan are the state.",
  evidence=[lq("Work progresses without duplication", "M5U3"),
            lq("Decisions remain aligned across sessions", "M5U3"),
            dq("has a maximum execution time of 59 minutes. This limit cannot be extended or bypassed.", "copilot-on-github"),
            dq("mention `@copilot` in a comment, or push commits directly to the branch.", "review-output"),
            dq("`timeout-minutes` (maximum value: `59`)", "agent-env")]),

# ---------------- D4 (3)
Q("x3-d4-required-check-events", "single", "D4", "M5U5", "analyse", also_units=["M5U3"], docs=["checks-troubleshoot"],
  stem="In a GitHub repository named Repo1, a workflow named `agent-eval` runs when the CI workflow completes (`on: workflow_run`). It evaluates the head commit of each pull request that an agent opens and reports a check named `agent-eval`, which a ruleset for `main` requires. The check passes on the head commit, but the pull requests stay blocked, and the check does not appear in their checks section.\n\n"
       "You need to ensure that the evaluation satisfies the required check. What should you do?",
  options=[
      opt("a", "Re-run `agent-eval` from the pull request, so that the check is linked to the pull request.", "Incorrect. A re-run keeps the event of the original run."),
      opt("b", "Add `checks: write` to the permissions of `agent-eval`.", "Incorrect. The check is already created. The problem is the event that triggered the run."),
      opt("c", "Trigger `agent-eval` with the `pull_request` event instead of `workflow_run`.", "Correct. Only runs triggered by certain events, `pull_request` among them, are evaluated for a pull request."),
      opt("d", "Rename the job so that its name matches the name of the workflow.", "Incorrect. The name already matches the required check. The event decides whether it counts."),
  ],
  answer=["c"],
  explanation="Required checks turn evaluation into a gate, but only checks from the right events count. For checks created by workflow jobs to be evaluated for a pull request, the run must be triggered by `push`, `pull_request`, `pull_request_review`, `pull_request_target`, `deployment` or `deployment_status`. A run triggered by `workflow_run` or `workflow_dispatch` can pass on the head commit and still never satisfy the rule.",
  takeaway="A required check counts only from `push`, `pull_request`, `pull_request_review`, `pull_request_target`, `deployment` or `deployment_status` runs.",
  evidence=[lq("GitHub also supports required status checks on pull requests, ensuring workflows must pass before changes are merged.", "M5U3"),
            lq("Required checks must pass", "M5U5"),
            dq("For checks created by workflow jobs to be evaluated for a pull request, the workflow run must be triggered by one of these events:", "checks-troubleshoot"),
            dq("Even if the checks pass for the head commit, they do not satisfy a required status check in a branch ruleset.", "checks-troubleshoot")]),

Q("x3-d4-otel-capture", "single", "D4", "M5U6", "analyse", docs=["otel"],
  stem="Your enterprise exports OpenTelemetry data from Copilot CLI to an observability platform to analyze agent failures. The traces show the sessions and the tool calls, but they contain no prompts, no tool arguments, and no tool results. You are an enterprise administrator.\n\n"
       "You need to ensure that the traces include tool arguments and tool output for failure analysis. What should you do?",
  options=[
      opt("a", "Increase the sampling rate of the exporter, so that complete spans are kept.", "Incorrect. Sampling decides how many traces are kept, not which content they hold."),
      opt("b", "Enable the Tool arguments and Tool output capture classes in managed settings.", "Correct. Content is excluded by default, and administrators enable each capture class separately."),
      opt("c", "Switch the export protocol of the exporter from HTTP to gRPC.", "Incorrect. The protocol changes the transport, not the captured content."),
      opt("d", "Add a `postToolUse` hook that prints each tool call to the session log.", "Incorrect. That writes to the session log, not to the exported traces."),
  ],
  answer=["b"],
  explanation="Failures are analyzed with logs, plans, traces and artifacts. Copilot's OpenTelemetry data excludes identifying attributes, prompts, responses, tool arguments, tool results and raw policy details by default, because they can contain sensitive data. Enterprise administrators enable only the capture classes that a use case needs, through managed settings.",
  takeaway="OTel from Copilot: content is off by default; administrators enable capture classes (prompts, responses, tool arguments, tool output) one by one.",
  evidence=[lq("How to analyze agent failures using logs, plans, and artifacts", "M5U6"),
            dq("By default, the data does not include directly identifying attributes, prompts, responses, tool arguments, tool results, or raw policy details.", "otel"),
            dq("Enterprise administrators can independently enable the following capture classes through managed settings:", "otel"),
            dq("Enable only the classes required for your use case.", "otel")]),

Q("x3-d4-validation-tools", "single", "D4", "M5U5", "apply", docs=["agent-settings"],
  stem="Copilot cloud agent works in a GitHub repository named Repo1. Repo1 runs a third-party security scanner as a required check on every pull request. The built-in security checks of the cloud agent conflict with that scanner and slow the agent down. You are a repository administrator.\n\n"
       "You need to remove the conflict and keep security as a merge gate. What should you do?",
  options=[
      opt("a", "Add a sentence to the repository instructions that tells the agent to skip its security checks.", "Incorrect. The built-in tools are a setting. An instruction does not switch them off."),
      opt("b", "Disable code scanning for Repo1, so that only the third-party scanner reports results.", "Incorrect. Code scanning of the repository is a different feature from the agent's validation tools."),
      opt("c", "Add the domain of the third-party scanner to the firewall allowlist of the agent.", "Incorrect. The firewall controls network access. It does not remove the conflict."),
      opt("d", "In the cloud agent settings of Repo1, disable the built-in validation tools, and keep the scanner as a required check.", "Correct. The setting removes the conflict, and the required check keeps security as a blocker."),
  ],
  answer=["d"],
  explanation="By default, the cloud agent checks the code it generates for security issues and asks Copilot code review for a second opinion before it completes the pull request. Administrators can disable these validation tools to make the agent faster or avoid conflicts with other security products. Security still blocks merges as long as a required check does.",
  takeaway="Built-in validation tools of the cloud agent: on by default, disabled in its settings by an administrator. The merge gate stays the required check.",
  evidence=[lq("Treat security alerts or failed checks as blockers", "M5U5"),
            dq("checks code it generates for security issues and gets a second opinion on its code with", "agent-settings"),
            dq("Optionally, you can choose to disable these tools to help", "agent-settings"),
            dq("work faster or avoid conflicts with other code quality or security products you're using.", "agent-settings")]),

# ---------------- D5 (3)
Q("x3-d5-stage-artifacts", "match", "D5", "M4U2", "understand",
  stem="Three agents work on a GitHub repository named Repo1. You map each stage of their work to the GitHub artifact that makes it reviewable.\n\n"
       "Which artifact should you use for each stage?",
  choices=[{"id": "plan", "text": "PR plan section or PLAN.md"}, {"id": "branch", "text": "Branch, commits, and pull request"},
           {"id": "runs", "text": "Actions runs, checks, and artifacts"}, {"id": "accept", "text": "CODEOWNERS, reviews, and required checks"},
           {"id": "env", "text": "Environments and approvals"}],
  targets=[
      {"id": "t1", "text": "Planning: define the goal, scope, success criteria, and risks", "answer": "plan", "rationale": "A plan section or a plan file makes the intent reviewable before execution."},
      {"id": "t2", "text": "Implementation: make changes in an isolated branch", "answer": "branch", "rationale": "Branch, commits and pull request bound the change."},
      {"id": "t3", "text": "Validation: produce evidence and results", "answer": "runs", "rationale": "Runs, checks and artifacts are the evidence."},
      {"id": "t4", "text": "Acceptance: apply policy and human judgment", "answer": "accept", "rationale": "Policy and people decide through CODEOWNERS, reviews and required checks."},
      {"id": "t5", "text": "Deployment: gate high-risk execution", "answer": "env", "rationale": "Environments and their approvals gate deployment."},
  ],
  explanation="In a multi-agent system, each stage needs an artifact that makes it reviewable. Agents own planning, implementation and validation inside their scope; acceptance and deployment belong to policy and people. Mapping stages to artifacts also shows where each agent stops.",
  takeaway="Plan → plan section · implement → branch and PR · validate → runs, checks, artifacts · accept → CODEOWNERS, reviews, required checks · deploy → environments.",
  evidence=[lq("Planning | Define goal, scope, success criteria, risks | PR plan section or PLAN.md", "M4U2"),
            lq("Implementation | Make changes in an isolated branch | branch + commits + PR", "M4U2"),
            lq("Validation | Produce evidence and results | Actions runs + checks + artifacts", "M4U2"),
            lq("Acceptance | Apply policy and human judgment | CODEOWNERS + reviews + required checks", "M4U2"),
            lq("Deployment | Gate high-risk execution | environments + approvals", "M4U2")]),

Q("x3-d5-boundary-model", "single", "D5", "M4U2", "evaluate",
  stem="Three agents open pull requests in a GitHub repository named Repo1. A team proposes a fourth agent: a lead agent that reviews the pull requests of the other agents and merges the ones it judges safe, so that people no longer need to approve them.\n\n"
       "You need to evaluate the proposal against the responsibility boundary model. What should you recommend?",
  options=[
      opt("a", "Accept the proposal, provided that the lead agent merges only after all the required checks pass.", "Incorrect. Checks are evidence. Acceptance still belongs to policy and human judgment."),
      opt("b", "Accept the proposal, and add the lead agent to the bypass list of the ruleset for `main`.", "Incorrect. A bypass removes every rule for the agent, the opposite of a boundary."),
      opt("c", "Reject the proposal: agents propose and produce evidence, and policy and reviewers decide whether changes merge.", "Correct. That is the responsibility boundary model."),
      opt("d", "Reject the proposal, and let each agent merge its own pull request after the checks pass.", "Incorrect. That moves acceptance to the agents as well."),
  ],
  answer=["c"],
  explanation="The safest boundary in GitHub is consistent: agents propose, humans and policy accept. Agents can open pull requests and produce evidence, and repository policy and reviewers decide whether changes merge. An agent that approves and merges the work of other agents crosses that boundary, however good its judgment.",
  takeaway="Agents propose; humans and policy accept. No agent approves or merges other agents' work.",
  evidence=[lq("In GitHub, it is usually safest to design multi-agent systems around a consistent boundary: agents propose; humans and policy accept.", "M4U2"),
            lq("Agents can open pull requests and produce evidence. Repository policy and reviewers determine whether changes can merge.", "M4U2"),
            lq("Acceptance | Apply policy and human judgment | CODEOWNERS + reviews + required checks", "M4U2")]),

Q("x3-d5-agent-precedence", "single", "D5", "M6U7", "apply", docs=["custom-agents"],
  stem="An enterprise named Ent1 defines a custom agent named `security-reviewer`. The organization Org1 in Ent1 defines a different agent profile with the same name, and a GitHub repository named Repo1 in Org1 defines a third one. A developer selects `security-reviewer` for a task in Repo1.\n\n"
       "You need to identify which profile is used. Which profile should you identify?",
  options=[
      opt("a", "The profile in Repo1", "Correct. The lowest level overrides the higher levels, so the repository profile wins."),
      opt("b", "The profile of Org1", "Incorrect. The organization profile overrides the enterprise one, but the repository profile overrides it."),
      opt("c", "The profile of Ent1", "Incorrect. The enterprise level has the lowest precedence."),
      opt("d", "The profile that was changed most recently", "Incorrect. The level decides, not the date of the change."),
  ],
  answer=["a"],
  explanation="Agents and their guardrails evolve, so their ownership must be clear. When profiles with the same name exist at several levels, the lowest level wins: repository over organization, organization over enterprise. A repository can therefore replace an organization's agent, which is a reason to protect `.github/agents/` with CODEOWNERS.",
  takeaway="Same agent name at several levels → repository > organization > enterprise.",
  evidence=[lq("Agent lifecycle management follows a continuous sequence of deployment, monitoring, updating, and eventual retirement.", "M6U7"),
            dq("In the case of naming conflicts, the lowest level configuration overrides higher-level configurations.", "custom-agents"),
            dq("This means that a repository-level agent would take precedence over an organization-level agent, and the organization-level agent would override an enterprise-level agent.", "custom-agents")]),

# ---------------- D6 (3)
Q("x3-d6-hook-events", "match", "D6", "M2U7", "apply", docs=["hooks-ref"],
  stem="GitHub Copilot cloud agent works in a GitHub repository named Repo1. The platform team adds hook configuration in `.github/hooks/` on the default branch for three needs.\n\n"
       "Which hook event should you use for each need?",
  choices=[{"id": "pre", "text": "preToolUse"}, {"id": "post", "text": "postToolUse"}, {"id": "err", "text": "errorOccurred"}, {"id": "start", "text": "sessionStart"}],
  targets=[
      {"id": "t1", "text": "Block a shell command that deletes files before it runs", "answer": "pre",
       "rationale": "`preToolUse` runs before each tool executes and can allow, deny or modify the call."},
      {"id": "t2", "text": "Record each completed tool call and its result for auditing", "answer": "post",
       "rationale": "`postToolUse` runs after each tool completes successfully."},
      {"id": "t3", "text": "Alert the on-call channel when an error occurs during the session", "answer": "err",
       "rationale": "`errorOccurred` fires when an error occurs during execution."},
  ],
  explanation="Hooks are enforceable control points that run independently of the model's reasoning. Learn names three patterns: pre-action hooks validate or block unsafe actions, post-action hooks log usage and outputs for auditing, and error hooks capture failures and trigger escalation. In Copilot, these map to `preToolUse`, `postToolUse` and `errorOccurred`. Only `preToolUse` can deny a call.",
  takeaway="Block → `preToolUse`. Audit → `postToolUse`. Alert on errors → `errorOccurred`.",
  evidence=[lq("Pre-action hooks Validate or block unsafe actions before execution", "M2U7"),
            lq("Post-action hooks Log tool usage, outputs, or decisions for auditing", "M2U7"),
            lq("Error hooks Capture failures and trigger escalation or alerting", "M2U7"),
            dq("Before each tool executes.", "hooks-ref"),
            dq("After each tool completes successfully.", "hooks-ref"),
            dq("An error occurs during execution.", "hooks-ref")]),

Q("x3-d6-env-statements", "statements", "D6", "M6U4", "understand", docs=["environments", "manage-environments"],
  stem="A workflow in a GitHub repository named Repo1 deploys changes that agents propose. The deploy job references an environment named `production`, which lists three teams as required reviewers and stores a secret named `PROD_DB_PASSWORD`.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "The deploy job cannot read `PROD_DB_PASSWORD` until one of the required reviewers approves the job.", "answer": "yes",
       "explanation": "If the environment requires approval, a job cannot access environment secrets until a required reviewer approves it."},
      {"id": "s2", "statement": "All three required reviewers must approve before the deploy job runs.", "answer": "no",
       "explanation": "Only one of the required reviewers needs to approve the job."},
      {"id": "s3", "statement": "If the workflow references an environment named `prod` by mistake, the run fails because `prod` does not exist.", "answer": "no",
       "explanation": "The run creates an environment named `prod`, which has none of the protection rules of `production`."},
  ],
  explanation="Production approvals must be explicit and owned by accountable roles, and environments implement them: one approval from the listed reviewers releases the job and, with it, the environment secrets. A typo in the environment name is a quiet risk, because GitHub creates a new, unprotected environment instead of failing.",
  takeaway="One reviewer approves. Secrets only after approval. A wrong environment name creates an unprotected environment.",
  evidence=[lq("Decision guidance: Production approvals should be explicit, auditable, and owned by accountable roles.", "M6U4"),
            dq("If the environment requires approval, a job cannot access environment secrets until one of the required reviewers approves it.", "environments"),
            dq("Only one of the required reviewers needs to approve the job for it to proceed.", "environments"),
            dq("Running a workflow that references an environment that does not exist will create an environment with the referenced name.", "manage-environments")]),

Q("x3-d6-permissions-risk", "single", "D6", "M6U5", "apply", docs=["actions-settings"],
  stem="An agent workflow in a GitHub repository named Repo1 opens pull requests in Repo1 only. It authenticates with a classic personal access token of a platform engineer that has the `repo` and `admin:org` scopes, because the token was already available. Repo1 allows GitHub Actions to create pull requests.\n\n"
       "You need to reduce the blast radius of the agent without stopping it from opening pull requests. What should you do?",
  options=[
      opt("a", "Rotate the personal access token every 30 days, and keep its scopes.", "Incorrect. Rotation shortens the life of a leaked token, but the token can still change the whole organization."),
      opt("b", "Use the `GITHUB_TOKEN` instead, with `contents: write` and `pull-requests: write` on the job that opens the pull request.", "Correct. The token is limited to Repo1 and to the permissions that the job needs."),
      opt("c", "Move the personal access token to an environment secret that requires an approval.", "Incorrect. The approval controls when the token is available, not what it can do."),
      opt("d", "Add an instruction that the agent must use the token only for pull requests in Repo1.", "Incorrect. Permissions define what the agent can do, regardless of intent."),
  ],
  answer=["b"],
  explanation="Permissions determine what an agent can actually do, regardless of intent. A personal token with organization administration scopes lets a small mistake become an organization-wide incident. Least privilege replaces it with a credential scoped to the repository and to the job's needs, which limits the blast radius and makes problems easier to contain.",
  takeaway="Blast radius = credential scope. Replace broad personal tokens with the narrowest credential that can do the job.",
  evidence=[lq("Permissions determine what an agent is actually capable of doing, regardless of intent.", "M6U5"),
            lq("Broad tokens can amplify small mistakes into large failures by allowing unintended changes across the system.", "M6U5"),
            lq("By applying least privilege, you limit the scope of what an agent can affect, reducing blast radius and making issues easier to contain and recover from.", "M6U5"),
            dq("setting to configure whether `GITHUB_TOKEN` can create and approve pull requests.", "actions-settings")]),
]
