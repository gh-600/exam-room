"""Full exam 5 (15 December 2026): the five most likely questions of each Learn module, 30 in all.
Each question follows one of the "likely questions" of the module's exam guide (guides/GH600-GUIA-EXAMEN-Mn.md)."""
from lib import Q, opt, dq, dn, YESNO, PART
from ev import LQ

STMT = YESNO

QUESTIONS = [

# =====================================================================  M1 · Foundations
Q("x5-m1-push-main", "single", "D6", "M1U4", "apply", also_units=["M6U3"], docs=["syntax", "ruleset-bypass"],
  stem="An agent runs in a GitHub Actions workflow in a repository named Repo1. The job authenticates with a personal access token (PAT) that is stored as a repository secret, because the agent must open pull requests in other repositories. The workflow sets `permissions: contents: read`.\n\n"
       "A governance policy states that the agent must never push directly to the `main` branch of Repo1.\n\n"
       "You need to enforce the policy. What should you do?",
  options=[
      opt("a", "Add a rule to the repository custom instructions that tells the agent to work only on feature branches.", "Incorrect. An instruction guides the agent but does not stop a push."),
      opt("b", "Keep the `permissions: contents: read` setting and add `pull-requests: write` to the job.", "Incorrect. `permissions` governs only the `GITHUB_TOKEN`. The PAT keeps its own access."),
      opt("c", "Create a ruleset on `main` that requires a pull request before merging and has no bypass actors.", "Correct. A ruleset applies to every credential, the PAT included."),
      opt("d", "Add a CODEOWNERS file that assigns the whole repository to the platform team.", "Incorrect. CODEOWNERS requests reviews on pull requests. It does not affect a direct push."),
  ],
  answer=["c"],
  explanation="A policy is enforced only when GitHub can block the action. Instructions orient the agent, and the `permissions` key changes only the `GITHUB_TOKEN`, so a job that pushes with a PAT ignores it. A ruleset on the branch applies whatever token is used, and it stays effective only if nobody, the agent included, is in its bypass list.",
  takeaway="\"Never push to `main`\" → ruleset on `main` with no bypass. `permissions` does not limit a PAT.",
  evidence=[LQ("enforcement requires the controls to be turned on", "M1U4"),
            LQ("If the platform can't enforce it", "M6U3"),
            dn("The `permissions` key modifies the default permissions granted to the `GITHUB_TOKEN`; it does not change the access of a personal access token or a GitHub App token that a step uses.", "syntax"),
            dn("Actors in the bypass list of a ruleset can bypass its rules, so an agent that must be governed by the ruleset must not be in that list.", "ruleset-bypass")]),

Q("x5-m1-no-checks", "single", "D1", "M1U4", "apply", docs=["agent-risks"],
  stem="Copilot cloud agent opens a pull request in a repository named Repo1. Repo1 has a required status check named `build`. The pull request shows no running checks, and the merge box reports that `build` is expected. The repository uses the default settings for Copilot cloud agent.\n\n"
       "You need to ensure that the checks run on the pull request. What should you do?",
  options=[
      opt("a", "Review the changes, and then, as a user with write access, select **Approve and run workflows**.", "Correct. By default, workflows on Copilot's pull requests wait for this approval."),
      opt("b", "Ask Copilot to push an empty commit to the branch of the pull request.", "Incorrect. A new push from Copilot is held for approval in the same way."),
      opt("c", "Open the Actions tab and re-run the last workflow run of the `build` workflow.", "Incorrect. A re-run uses the original commit and does not start runs for the pull request."),
      opt("d", "Add Copilot cloud agent to the bypass list of the ruleset that requires `build`.", "Incorrect. A bypass skips the check instead of running it, and it removes a guardrail."),
  ],
  answer=["a"],
  explanation="Workflow runs on an agent's pull request can use secrets and write permissions, so GitHub holds them until a person has looked at the code. A user with write access reviews the diff and approves the runs. Approving runs is not approving the pull request: the review that merges it is a separate step.",
  takeaway="Copilot PR without checks → a user with write access reviews and selects **Approve and run workflows**.",
  evidence=[LQ("Approve and run workflows", "M1U4"),
            dq("a user with write access to the repository clicks the Approve and run workflows button", "agent-risks")]),

Q("x5-m1-codeowners", "single", "D6", "M1U4", "analyse", also_units=["M2U5"], docs=["branch-protection", "codeowners"],
  stem="A repository named Repo1 contains a CODEOWNERS file with the following line:\n\n"
       "```\n/infra/ @contoso/platform\n```\n\n"
       "A ruleset on `main` requires a pull request with one approval. An agent's pull request that changed files in `infra/` was merged after one approval from a developer who is not on the platform team.\n\n"
       "You need to ensure that changes to `infra/` cannot be merged without an approval from the platform team. What should you do?",
  options=[
      opt("a", "Increase the number of required approvals in the ruleset to two.", "Incorrect. Two approvals can still come from people outside the platform team."),
      opt("b", "Add `@contoso/platform` as a required reviewer in the pull request template.", "Incorrect. A template orients the author but enforces nothing."),
      opt("c", "Move the CODEOWNERS file to the `.github` directory.", "Incorrect. The location is valid already. The file requests reviews but does not require them."),
      opt("d", "Enable **Require review from Code Owners** in the ruleset on `main`.", "Correct. The owners' review becomes a merge condition."),
  ],
  answer=["d"],
  explanation="CODEOWNERS only identifies the owners and requests their review automatically. The review becomes mandatory when the branch rule requires it. Combined with a required pull request, a high-risk path cannot be merged without the right experts.",
  takeaway="CODEOWNERS alone requests reviews. **Require review from Code Owners** makes them mandatory.",
  evidence=[LQ("when combined with required review policies", "M2U5"),
            dq("to require review from a code owner when the pull request affects code that has a designated owner, select Require review from Code Owners.", "branch-protection")]),

Q("x5-m1-trail", "multiple", "D1", "M1U5", "analyse", docs=["responsible-use"], select=2,
  stem="An agent's pull request was merged into a repository named Repo1. The pull request has small, focused commits, passing required checks and two approvals. It has no description and no linked issue. During an audit, nobody can explain what the agent was asked to do or how it intended to do it.\n\n"
       "You need to identify the missing elements of the minimum audit trail. Which two elements should you identify? " + PART,
  options=[
      opt("a", "A stated goal, such as a linked issue", "Correct. Nothing records what the agent was asked to do."),
      opt("b", "The results of the workflow runs", "Incorrect. The required checks passed, so the run results exist."),
      opt("c", "An inspectable plan in the pull request", "Correct. Nothing records the approach that the reviewers approved."),
      opt("d", "Approvals from reviewers", "Incorrect. The pull request has two approvals."),
      opt("e", "A commit history of the change", "Incorrect. The commits exist and are focused."),
  ],
  answer=["a", "c"],
  explanation="Traceability needs the whole chain: why the work started (the goal), how the agent meant to do it (the plan), what changed (commits), how it was validated (checks) and who accepted it (reviews). Passing checks and approvals do not replace the first two links: without them, a reviewer can only judge the diff, not whether it does what was asked.",
  takeaway="Minimum trail: goal → plan → commits → checks → reviews. Checks and approvals do not replace the goal and the plan.",
  evidence=[LQ("Planless execution", "M1U5"),
            LQ("A passing build does not automatically mean", "M1U5")]),

Q("x5-m1-dependency-pr", "single", "D1", "M1U6", "evaluate",
  stem="An agent opens a pull request that updates a NuGet package. Besides the project file, the pull request changes `appsettings.json` and `.github/workflows/ci.yml`. All required checks pass. You are the reviewer.\n\n"
       "You need to review the pull request in line with the contributor model. What should you do?",
  options=[
      opt("a", "Approve the pull request, because the required checks pass.", "Incorrect. Accepting work because automation produced it is excessive trust."),
      opt("b", "Ask why the extra files changed, confirm that the checks cover that risk, and require a review from their owners.", "Correct. The agent's work is judged like any contributor's: scope, evidence and ownership."),
      opt("c", "Reject the pull request, because an AI agent wrote it.", "Incorrect. Rejecting work because \"AI wrote it\" is excessive suspicion."),
      opt("d", "Revert the changes to the two extra files yourself, and then approve the pull request.", "Incorrect. You would hide a scope problem without learning why the agent made the changes."),
  ],
  answer=["b"],
  explanation="The contributor model treats agent output like the work of a human contributor: neither trusted nor rejected because of who wrote it. A dependency update that also edits configuration and a workflow is out of its expected scope, so the reviewer asks why, checks that the validation covers the extra risk and brings in the owners of those files.",
  takeaway="Agent PR out of scope → ask why, check the evidence, involve the owners. Neither \"CI passed\" nor \"AI wrote it\" is a reason.",
  evidence=[LQ("Excessive suspicion", "M1U6"),
            LQ("Excessive trust", "M1U6")]),

# =====================================================================  M2 · Architecture and SDLC integration
Q("x5-m2-plan-first", "single", "D1", "M2U4", "apply",
  stem="Developers start agent work in a repository named Repo1 in two ways: by assigning issues to Copilot cloud agent and from the **Agents** tab. Changes to `src/Payments/` must have their approach approved by a person before any code is written. Other paths have no such rule.\n\n"
       "You need to design the workflow for `src/Payments/`. What should you recommend?",
  options=[
      opt("a", "Start all work on `src/Payments/` from the **Agents** tab, because it shows a plan before the agent starts.", "Incorrect. The entry point does not decide when a person validates the plan."),
      opt("b", "Use a plan-first pull request for `src/Payments/`: the agent proposes a plan, and code is written only after a person approves it.", "Correct. Validation happens before any code is written, whatever the entry point."),
      opt("c", "Let the agent write the plan and the code in the same pull request, and require two approvals before merging.", "Incorrect. That validates the plan before merge, after the code exists."),
      opt("d", "Add a custom instruction that tells the agent to wait for approval before editing files in `src/Payments/`.", "Incorrect. An instruction guides the agent but does not create an approval step."),
  ],
  answer=["b"],
  explanation="Both entry points end in a pull request, so the design decision is when a person validates the approach. Plan and code in the same pull request also gets validated, but only before merge. For high-risk paths, plan-first moves the validation before any code is written.",
  takeaway="High-risk path that needs approval before code → plan-first PR. The entry point (issue or Agents tab) does not matter.",
  evidence=[LQ("Use plan-first for high-risk work", "M2U4"),
            LQ("Human validation happens before any code is written.", "M2U4")]),

Q("x5-m2-planner-profile", "dropdown", "D2", "M2U4", "apply", also_units=["M2U7"], docs=["custom-agents"],
  stem="You create a custom agent profile for Copilot cloud agent named `planner`. The agent must meet the following requirements:\n\n"
       "- It must read and search the repository but must not modify files or run commands.\n"
       "- It must run only when a developer selects it, never because Copilot chooses it for a task.\n\n"
       "You need to complete the profile. How should you complete the configuration?",
  template="---\nname: planner\ndescription: Proposes an implementation plan for review\ntools: [[tools]]\n[[invoke]]: true\n---\n\nAnalyze the request and write a step-by-step plan. Do not change any files.\n",
  blanks={
      "tools": {"options": ["[\"*\"]", "[\"read\", \"search\", \"edit\"]", "[\"read\", \"search\"]"], "answer": "[\"read\", \"search\"]",
                "rationale": "`read` and `search` cannot change anything. `edit` modifies files, and `[\"*\"]` enables every tool, like omitting the property."},
      "invoke": {"options": ["disable-model-invocation", "infer", "user-invocable"], "answer": "disable-model-invocation",
                 "rationale": "`disable-model-invocation: true` stops Copilot from selecting the agent on its own, so it must be selected manually. `infer` is the retired name and would need `false`, and `user-invocable` controls whether users can select it."},
  },
  explanation="A planning agent is limited to read-only tools so that it cannot change files while it plans. An instruction not to edit is guidance; the tool list is the enforcement. Separately, `disable-model-invocation: true` keeps a specialized agent from being picked automatically.",
  takeaway="Planner: `tools: [\"read\", \"search\"]`. Manual-only agent: `disable-model-invocation: true`.",
  evidence=[LQ("A planning agent should be limited to read-only tools", "M2U4"),
            LQ("Use read-only toolsets for planning and review agents.", "M2U7"),
            dq("Omit the tools property entirely or use tools: [\"*\"] to enable all available tools.", "custom-agents"),
            dq("When true, the agent must be manually selected.", "custom-agents")]),

Q("x5-m2-plan-check", "single", "D1", "M2U3", "apply", also_units=["M2U5"],
  stem="A team requires every agent pull request in a repository named Repo1 to include a `## Plan` section in its description. Several agent pull requests were merged without the section.\n\n"
       "You need to ensure that a pull request without the section cannot be merged. What should you do?",
  options=[
      opt("a", "Add a pull request template that contains a `## Plan` heading.", "Incorrect. A template pre-fills the description, but the author can delete the section."),
      opt("b", "Add a repository custom instruction that tells agents to always include a plan.", "Incorrect. An instruction guides the agent, but nothing blocks the merge if it is ignored."),
      opt("c", "Add a label named `needs-plan` to every agent pull request.", "Incorrect. A label is information, not a merge condition."),
      opt("d", "Add a workflow that fails when the description lacks the section, and make it a required status check.", "Correct. A required check blocks the merge until the plan is there."),
  ],
  answer=["d"],
  explanation="Templates and instructions make the right behavior likely; only a required check makes it mandatory. A small workflow that inspects the pull request body turns the plan requirement into a signal that rulesets or branch protection enforce.",
  takeaway="Must have a plan → workflow that validates the description + required status check.",
  evidence=[LQ("When this workflow is configured as a required check", "M2U3"),
            LQ("can't be merged without visibility from the right experts", "M2U5")]),

Q("x5-m2-risk-routing", "match", "D1", "M2U7", "apply", also_units=["M6U2"], docs=["auto-merge", "environments"],
  stem="A repository named Repo1 receives agent pull requests that change different paths. Each kind of change needs a control that matches its risk.\n\n"
       "Which control should you use for each kind of change?",
  choices=[
      {"id": "auto", "text": "Auto-merge after the required checks pass"},
      {"id": "review", "text": "Pull request with required checks and one approval"},
      {"id": "owners", "text": "Required review from Code Owners and strict rulesets"},
      {"id": "env", "text": "Environment with required reviewers"},
      {"id": "bypass", "text": "Agent added to the bypass list of the ruleset"},
  ],
  targets=[
      {"id": "t1", "text": "A typo fix in `docs/`", "answer": "auto", "rationale": "Low risk and easy to revert: the checks are enough, and auto-merge removes the wait for a click."},
      {"id": "t2", "text": "A minor version update in a package manifest", "answer": "review", "rationale": "Medium risk: checks plus one person who looks at the change."},
      {"id": "t3", "text": "A change to `.github/workflows/ci.yml`", "answer": "owners", "rationale": "Small diff, big consequence: the owners of the pipeline must approve."},
      {"id": "t4", "text": "A deployment to production", "answer": "env", "rationale": "The job waits until a named reviewer approves it."},
  ],
  explanation="Autonomy is matched to consequence. Low-risk paths can merge on their own once the checks pass, because auto-merge waits for every required check and review. Workflow and infrastructure paths are high risk whatever the size of the diff. A production deployment is gated at the job, with an environment. A bypass is never a control: it removes all of them.",
  takeaway="`docs/` → auto-merge after checks · dependencies → checks + review · workflows and `infra/` → code owners + strict rules · production → environment. Never a bypass.",
  evidence=[LQ("Treat changes to `.github/workflows/`", "M6U2"),
            LQ("agent can merge low-risk PRs after checks", "M6U2"),
            dn("Auto-merge merges a pull request automatically when all required reviews are met and all required status checks have passed.", "auto-merge"),
            dq("If the environment requires approval, a job cannot access environment secrets until one of the required reviewers approves it.", "environments")]),

Q("x5-m2-tools-statements", "statements", "D2", "M2U7", "understand", docs=["custom-agents"],
  stem="You write custom agent profiles for Copilot cloud agent in the `.github/agents` directory of a repository named Repo1.\n\n" + STMT,
  items=[
      {"id": "s1", "statement": "A profile that has no `tools` property gives the agent access to all available tools.", "answer": "yes",
       "explanation": "Omitting `tools` is the same as `tools: [\"*\"]`: every tool, including the tools of configured MCP servers."},
      {"id": "s2", "statement": "A profile that contains `tools: []` gives the agent no tools.", "answer": "yes",
       "explanation": "An empty list disables all tools."},
      {"id": "s3", "statement": "Adding the name of another custom agent to the `tools` list allows the agent to delegate work to it.", "answer": "no",
       "explanation": "Unrecognized tool names are ignored. Delegation needs the `agent` tool alias."},
  ],
  explanation="The `tools` property is the enforcement of least privilege in an agent profile: omitted means all, empty means none, and a list means exactly those. Names that are not tools are ignored silently, so writing an agent's name does nothing; to let an agent call other custom agents, the profile includes the `agent` tool alias.",
  takeaway="No `tools` = all · `[]` = none · list = only those. Delegation = the `agent` alias, not an agent's name.",
  evidence=[dq("Omit the tools property entirely or use tools: [\"*\"] to enable all available tools.", "custom-agents"),
            dq("Use an empty list (tools: []) to disable all tools for the agent.", "custom-agents"),
            dq("All unrecognized tool names are ignored", "custom-agents")]),

# =====================================================================  M3 · Tooling, MCP and execution environments
Q("x5-m3-job-permissions", "dropdown", "D2", "M3U2", "apply", also_units=["M6U5"], docs=["syntax"],
  stem="A workflow in a repository named Repo1 runs an agent that reviews pull requests. The job named `review` checks out the code and submits a review comment with `gh pr review --comment`. The step fails with `Resource not accessible by integration`.\n\n"
       "The workflow must follow least privilege. You need to complete the job. How should you complete the workflow?",
  template="on: pull_request\n\npermissions:\n  contents: read\n\njobs:\n  review:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: [[contents]]\n      [[scope]]: write\n    steps:\n      - uses: actions/checkout@v5\n      - run: gh pr review \"$PR\" --comment --body-file review.md\n        env:\n          GH_TOKEN: ${{ github.token }}\n          PR: ${{ github.event.pull_request.number }}\n",
  blanks={
      "contents": {"options": ["none", "read", "write"], "answer": "read",
                   "rationale": "A job-level block replaces the workflow-level block, so the job must repeat `contents: read` for `actions/checkout`. `write` exceeds the need, and `none` breaks the checkout."},
      "scope": {"options": ["checks", "issues", "pull-requests"], "answer": "pull-requests",
                "rationale": "Submitting a pull request review needs `pull-requests: write`."},
  },
  explanation="`Resource not accessible by integration` means that the `GITHUB_TOKEN` lacks a permission. The fix is to add the specific scope to the specific job, not `write-all` or a PAT. When a job declares `permissions`, that block replaces the workflow's, and every scope that it does not name is set to `none`.",
  takeaway="403 from the token → add the exact scope to the exact job, and repeat `contents: read` if the job checks out code.",
  evidence=[LQ("All API requests must be authenticated", "M3U2"),
            dn("Permissions can be set for the whole workflow or for a single job. When you specify any permission, all the permissions that you do not specify are set to no access, except `metadata`, which always gets read access.", "syntax")]),

Q("x5-m3-mcp-secret", "single", "D2", "M3U3", "apply", docs=["mcp-config", "agent-secrets"],
  stem="You add an MCP server named Server1 to the MCP configuration of Copilot cloud agent in a repository named Repo1. Server1 requires an API key in the `Authorization` header.\n\n"
       "You need to provide the API key to Server1 without storing it in the repository. What should you do?",
  options=[
      opt("a", "Store the key as a GitHub Actions repository secret named `SERVER1_KEY`, and reference `$SERVER1_KEY` in `headers`.", "Incorrect. Actions secrets are not passed to Copilot cloud agent."),
      opt("b", "Store the key as an Agents secret named `SERVER1_KEY`, and reference `$SERVER1_KEY` in `headers`.", "Incorrect. Only Agents secrets whose names start with `COPILOT_MCP_` reach the MCP configuration."),
      opt("c", "Store the key as an Agents secret named `COPILOT_MCP_SERVER1_KEY`, and reference `$COPILOT_MCP_SERVER1_KEY` in `headers`.", "Correct. The prefix makes the secret available to the MCP configuration."),
      opt("d", "Write the key in the `headers` of the MCP configuration, and restrict the settings page to administrators.", "Incorrect. The key would be stored in plain text in the configuration."),
  ],
  answer=["c"],
  explanation="Copilot cloud agent has its own secret store, separate from the secrets of GitHub Actions. For MCP servers, only Agents secrets and variables whose names start with `COPILOT_MCP_` are passed to the configuration, where they are referenced as `$NAME` or `${NAME}`.",
  takeaway="MCP credential for the cloud agent → Agents secret named `COPILOT_MCP_…`, referenced in the configuration.",
  evidence=[LQ("An organization configures an MCP registry", "M3U3"),
            dq("Only Agents secrets and variables with names prefixed with COPILOT_MCP_ will be available to your MCP configuration.", "mcp-config"),
            dq("Referenced names must start with COPILOT_MCP_.", "mcp-config")]),

Q("x5-m3-registry-statements", "statements", "D2", "M3U3", "understand", also_units=["M3U5"], docs=["registry-restrict", "firewall"],
  stem="An organization named Org1 publishes an MCP registry and sets **Restrict MCP access to registry servers** to **Registry only**. Copilot cloud agent is enabled for the repositories of Org1, with the default firewall.\n\n" + STMT,
  items=[
      {"id": "s1", "statement": "The **Registry only** setting prevents Copilot cloud agent from using an MCP server that is not in the registry.", "answer": "no",
       "explanation": "Registry enforcement applies to IDEs and Copilot CLI, not to Copilot cloud agent."},
      {"id": "s2", "statement": "The **Registry only** setting blocks Copilot connectors on the clients that enforce the policy.", "answer": "yes",
       "explanation": "Only registry servers may run, so connectors are blocked. **Allow all** permits them."},
      {"id": "s3", "statement": "The firewall of Copilot cloud agent filters the network traffic of the MCP servers that are configured for the repository.", "answer": "no",
       "explanation": "The firewall does not apply directly to MCP servers, other than the built-in Playwright server."},
  ],
  explanation="Each MCP control has its own scope. The registry and its **Registry only** policy decide which servers can run in IDEs and Copilot CLI, and they block connectors there. Copilot cloud agent uses the servers configured for the repository, and its firewall filters processes that the agent starts, not the configured MCP servers.",
  takeaway="Registry only → IDEs and CLI, blocks connectors, not the cloud agent. The firewall does not filter MCP servers.",
  evidence=[LQ("The organization defines an allow list policy for approved servers", "M3U3"),
            dq("Only servers from the registry may run, so users can't use", "registry-restrict"),
            dq("The firewall does not apply directly to other MCP servers", "firewall")]),

Q("x5-m3-setup-steps", "dropdown", "D2", "M3U4", "apply", docs=["agent-env"],
  stem="Copilot cloud agent fails to build a repository named Repo1, because the project targets .NET 9 and the SDK is missing from the agent's environment. You decide to install the SDK before the agent starts.\n\n"
       "You need to complete the file. How should you complete the configuration?",
  template="# File: [[path]]\nname: Copilot Setup Steps\non: workflow_dispatch\n\njobs:\n  [[job]]:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: [[contents]]\n    steps:\n      - uses: actions/checkout@v5\n      - uses: actions/setup-dotnet@v4\n        with:\n          dotnet-version: \"9.0.x\"\n",
  blanks={
      "path": {"options": [".github/copilot-setup-steps.yml", ".github/workflows/copilot-setup-steps.yml", ".github/workflows/setup.yml"], "answer": ".github/workflows/copilot-setup-steps.yml",
               "rationale": "Copilot reads only `.github/workflows/copilot-setup-steps.yml`, on the default branch."},
      "job": {"options": ["copilot-setup-steps", "setup", "steps"], "answer": "copilot-setup-steps",
              "rationale": "The file must contain a single job named `copilot-setup-steps`; Copilot ignores other jobs."},
      "contents": {"options": ["none", "read", "write"], "answer": "read",
                   "rationale": "The checkout needs read access. The setup steps do not need to write."},
  },
  explanation="The setup steps file prepares the agent's environment deterministically before the session starts: SDKs, tools and dependencies. It looks like a workflow, but Copilot uses it only with the exact path and job name, and only from the default branch. It applies to Copilot cloud agent, not to Copilot CLI that runs on a developer's computer or in another workflow.",
  takeaway="`.github/workflows/copilot-setup-steps.yml`, one job named `copilot-setup-steps`, on the default branch.",
  evidence=[dq("located at .github/workflows/copilot-setup-steps.yml within your repository", "agent-env"),
            dq("The copilot-setup-steps.yml workflow won't trigger unless it's present on your default branch.", "agent-env")]),

Q("x5-m3-token-pr", "single", "D2", "M3U5", "apply", docs=["github-token"],
  stem="A scheduled workflow in a repository named Repo1 runs an agent that updates documentation and opens a pull request with `gh pr create`. The step authenticates with the `GITHUB_TOKEN`. The CI workflow of Repo1 runs on `pull_request`, but its runs on these pull requests do not start until someone approves them.\n\n"
       "You need to ensure that CI runs on these pull requests without manual approval. What should you do?",
  options=[
      opt("a", "Create the pull request with an installation access token of a GitHub App.", "Correct. Events from a GitHub App token start workflow runs normally."),
      opt("b", "Add `pull-requests: write` to the permissions of the job that creates the pull request.", "Incorrect. The job can already create the pull request. The permission does not change how runs are triggered."),
      opt("c", "Add `workflow_dispatch` to the triggers of the CI workflow.", "Incorrect. The pull request still does not start a run, and a manual trigger is not a pull request check."),
      opt("d", "Set `permissions: write-all` in the workflow that creates the pull request.", "Incorrect. Broader permissions do not change the trigger rule and break least privilege."),
  ],
  answer=["a"],
  explanation="Events caused by the `GITHUB_TOKEN` do not start new workflow runs automatically, which prevents recursive runs. For pull requests that a workflow creates or updates with the token, GitHub.com creates the runs but holds them for approval. To get checks without approval, the workflow creates the pull request with a GitHub App installation token or a personal access token.",
  takeaway="PR from a workflow must run CI on its own → create it with a GitHub App token (or a PAT), not the `GITHUB_TOKEN`.",
  evidence=[LQ("Other authentication methods, such as GitHub App tokens", "M3U5"),
            dq("instead of GITHUB_TOKEN when creating or updating the pull request.", "github-token")]),

# =====================================================================  M4 · Multi-agent systems
Q("x5-m4-shared-branch", "single", "D5", "M4U4", "analyse", docs=["concurrency"],
  stem="Two agents in a repository named Repo1, a dependency agent and a refactoring agent, push commits to the same branch, `agents/maintenance`. Each push starts the CI workflow. The following table shows the last runs.\n\n"
       "| Run | Commit by | Result |\n|---|---|---|\n| 101 | Dependency agent | Failure |\n| 102 | Refactoring agent | Canceled |\n| 103 | Dependency agent | Failure |\n| 104 | Refactoring agent | Canceled |\n\n"
       "Nobody can tell which agent caused each failure. You need to redesign the workflow. What should you do?",
  options=[
      opt("a", "Give each agent its own branch and its own pull request.", "Correct. Each agent's changes and checks become separate and attributable."),
      opt("b", "Add a concurrency group with `cancel-in-progress: true` to the CI workflow.", "Incorrect. It cancels older runs but leaves the agents mixed on one branch."),
      opt("c", "Increase the number of retries of the failing job to three.", "Incorrect. Retries hide the failure instead of isolating its cause."),
      opt("d", "Run both agents in the same job so that they share one workflow run.", "Incorrect. Sharing the execution context makes ownership even less clear."),
  ],
  answer=["a"],
  explanation="When agents share a branch or workflow context, commits interleave, runs cancel each other and ownership becomes ambiguous. Isolation per agent, one branch, one pull request and one workflow with minimal permissions, makes each change and each failure attributable and each rollback safe. Concurrency controls when runs execute; it does not separate the agents.",
  takeaway="Agents that share a branch thrash → one branch and one PR per agent. A concurrency group is not isolation.",
  evidence=[LQ("you can end up with interleaved commits", "M4U4")]),

Q("x5-m4-workflow-run", "dropdown", "D5", "M4U3", "apply", docs=["events"],
  stem="A workflow named `Dependency agent` updates dependencies in a repository named Repo1. A second workflow must run a review agent, but only after `Dependency agent` finishes successfully.\n\n"
       "You need to complete the second workflow. How should you complete the workflow?",
  template="on:\n  [[event]]:\n    workflows: [\"Dependency agent\"]\n    types: [[[types]]]\n\njobs:\n  review:\n    if: ${{ [[condition]] }}\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo \"Run the review agent\"\n",
  blanks={
      "event": {"options": ["workflow_call", "workflow_dispatch", "workflow_run"], "answer": "workflow_run",
                "rationale": "`workflow_run` starts a workflow when another workflow is requested or completes."},
      "types": {"options": ["completed", "in_progress", "requested"], "answer": "completed",
                "rationale": "`completed` fires when the other workflow finishes, whatever its result."},
      "condition": {"options": ["github.event.workflow_run.conclusion == 'success'", "needs.dependency.result == 'success'", "success()"], "answer": "github.event.workflow_run.conclusion == 'success'",
                    "rationale": "The run starts on every completion, so the job checks the conclusion of the triggering run. `needs` and `success()` refer to jobs of the same run."},
  },
  explanation="Sequential orchestration across workflows uses `workflow_run`. The event fires on every completion, including failures, so the gate is a condition on `github.event.workflow_run.conclusion`. Inside one workflow, the same gate is `needs`.",
  takeaway="`on: workflow_run` + `types: [completed]` + `if: github.event.workflow_run.conclusion == 'success'`.",
  evidence=[LQ("Use this pattern when one agent's output must be validated", "M4U3"),
            dq("A workflow run is triggered regardless of the conclusion of the previous workflow.", "events")]),

Q("x5-m4-agent-scope", "match", "D5", "M4U2", "apply",
  stem="A repository named Repo1 uses three specialized agents. Each agent has a narrow scope by path and type of change.\n\n"
       "Which agent should you assign to each task?",
  choices=[
      {"id": "dep", "text": "Dependency agent"},
      {"id": "ref", "text": "Refactoring agent"},
      {"id": "sec", "text": "Security agent"},
  ],
  targets=[
      {"id": "t1", "text": "Update a package version in `Directory.Packages.props` and regenerate `packages.lock.json`", "answer": "dep",
       "rationale": "Manifests and lockfiles belong to the dependency agent."},
      {"id": "t2", "text": "Extract an interface from a class in `src/Orders/`", "answer": "ref",
       "rationale": "The refactoring agent works in `src/` and does not touch manifests, lockfiles or workflows."},
      {"id": "t3", "text": "Summarize the code scanning alerts of a pull request in a comment", "answer": "sec",
       "rationale": "The security agent validates and reports. It changes code only when the task is explicitly a security fix."},
  ],
  explanation="Narrow, enforceable scopes prevent agents from colliding: each agent owns a type of change and a set of paths, and its completion signals are verifiable in GitHub. The scopes are enforced by CODEOWNERS and rulesets, not only by the agents' instructions.",
  takeaway="Dependencies → manifests and lockfiles · refactoring → `src/`, never manifests, lockfiles or workflows · security → validates and reports.",
  evidence=[LQ("The dependency agent may modify dependency manifests and lockfiles.", "M4U2"),
            LQ("The refactoring agent may modify", "M4U2")]),

Q("x5-m4-escalate", "single", "D5", "M4U5", "evaluate", also_units=["M4U7"],
  stem="An agent in a repository named Repo1 is fixing a failing build. The run history shows that the required check `build` has failed eight times in a row with the same error. After each failure, the agent changes the code and pushes again.\n\n"
       "You need to change the agent's behavior. What should the agent do?",
  options=[
      opt("a", "Retry until the check passes, with up to twenty attempts.", "Incorrect. More attempts add noise without changing the cause."),
      opt("b", "Mark the `build` step with `continue-on-error: true` so that the pull request can progress.", "Incorrect. It weakens the check instead of fixing the problem."),
      opt("c", "Stop after the second identical failure, and escalate with links to the runs and a summary of what was tried.", "Correct. A repeated failure signature is the signal to stop and hand over to a person."),
      opt("d", "Open a new pull request from a new branch and start again.", "Incorrect. The same failure follows the agent to the new branch."),
  ],
  answer=["c"],
  explanation="Bounded retries are a recovery pattern; endless retries are flapping. When a required check fails twice with the same signature, the agent stops and escalates with a short report: what failed, what it tried and which options remain. A person then decides, with the evidence in GitHub.",
  takeaway="Same required check fails twice → stop and escalate with links and a summary. Never `continue-on-error`.",
  evidence=[LQ("if required checks fail twice with the same failure signature", "M4U5"),
            LQ("Escalation should include a short report", "M4U5"),
            LQ("flapping", "M4U7")]),

Q("x5-m4-failure-modes", "statements", "D5", "M4U7", "understand",
  stem="You review the state of several agent pull requests in a repository named Repo1.\n\n" + STMT,
  items=[
      {"id": "s1", "statement": "A pull request that has no workflow runs and no artifacts is an example of partial execution.", "answer": "yes",
       "explanation": "The pull request exists, but the evidence or validation is missing."},
      {"id": "s2", "statement": "Two agent pull requests that block each other with merge conflicts are an example of conflicting outputs.", "answer": "yes",
       "explanation": "The outputs of the agents collide and cannot both be merged."},
      {"id": "s3", "statement": "A pull request that has waited three days for a required approval is an example of flapping.", "answer": "no",
       "explanation": "Flapping is reruns without convergence. A missing approval is a stalled workflow."},
  ],
  explanation="Naming the failure mode decides the recovery. Partial execution means a pull request without evidence; a stalled flow means checks that keep failing or approvals that never come; conflicting outputs means pull requests that block each other; flapping means workflows that rerun without converging.",
  takeaway="Partial = no evidence · stalled = waiting forever · conflicting = PRs block each other · flapping = reruns without convergence.",
  evidence=[LQ("partial execution", "M4U7"),
            LQ("flapping", "M4U7")]),

# =====================================================================  M5 · Memory, state and evaluation
Q("x5-m5-memory-rule", "single", "D3", "M5U2", "apply", also_units=["M5U4"], docs=["memory"],
  stem="Copilot Memory is enabled for a repository named Repo1. Copilot has stored a repository fact that says that C# code is formatted with `dotnet format`. The team requires that the agent apply this rule in every session.\n\n"
       "You need to make sure that the rule always reaches the agent. What should you do?",
  options=[
      opt("a", "Keep the stored fact and wait until Copilot validates it against the current branch.", "Incorrect. A validated fact is still used only when Copilot judges it relevant, not in every session."),
      opt("b", "Enable Copilot Memory for every developer who works on Repo1.", "Incorrect. That changes who can use memory, not whether the rule is always applied."),
      opt("c", "Ask the agent to remember the rule at the start of each task.", "Incorrect. A chat request is not durable and depends on someone remembering to ask."),
      opt("d", "Add the rule to the repository custom instructions in `.github/copilot-instructions.md`.", "Correct. Custom instructions are provided consistently to the agent."),
  ],
  answer=["d"],
  explanation="Copilot Memory stores facts that Copilot validates against the current code before using them, so a fact is not a rule that is always followed. A rule that must apply in every session belongs in the repository custom instructions, which are versioned and reviewed like code.",
  takeaway="Rule for every session → repository custom instructions. Copilot Memory is useful context, not a guaranteed rule.",
  evidence=[LQ("Validation rules live in repository instructions", "M5U4"),
            dq("To provide instructions consistently, use custom instructions instead.", "memory")]),

Q("x5-m5-netsdk", "single", "D4", "M5U6", "analyse", docs=["agent-env"],
  stem="Copilot cloud agent works on an issue in a repository named Repo1. The session log contains the following error:\n\n"
       "```\nerror NETSDK1045: The current .NET SDK does not support targeting .NET 9.0.\n```\n\n"
       "The project must keep targeting .NET 9. You need to fix the cause. What should you do?",
  options=[
      opt("a", "Add a custom instruction that tells the agent to change the target framework to `net8.0`.", "Incorrect. It changes a requirement to hide an environment problem."),
      opt("b", "Install the .NET 9 SDK in the `copilot-setup-steps.yml` file of the repository.", "Correct. The environment lacks the SDK, so the fix is in the environment."),
      opt("c", "Remove `build` from the required status checks until the agent finishes.", "Incorrect. Weakening a check never fixes an agent failure."),
      opt("d", "Rewrite the issue with more detailed acceptance criteria.", "Incorrect. The agent did not reason badly; it lacked a tool."),
  ],
  answer=["b"],
  explanation="Failure analysis starts with the cause. A reasoning failure is fixed in the instructions, a context failure in memory and state, and an environment or tool failure in configuration. A missing SDK is an environment failure, so the setup steps install it before the agent starts.",
  takeaway="Missing SDK or tool → environment → `copilot-setup-steps.yml`. Never relax the check.",
  evidence=[LQ("Update workflow files in .github/workflows/", "M5U6"),
            dq("Pre-install tools and dependencies so", "agent-env")]),

Q("x5-m5-pending-check", "single", "D4", "M5U5", "analyse", docs=["checks-troubleshoot"],
  stem="A repository named Repo1 has a required status check named `tests`. The workflow that reports `tests` starts with the following trigger:\n\n"
       "```yaml\non:\n  pull_request:\n    paths:\n      - \"src/**\"\n```\n\n"
       "An agent pull request that changes only files in `docs/` cannot be merged, because `tests` stays in the *Pending* state.\n\n"
       "You need to allow such pull requests to merge without weakening the check. What should you do?",
  options=[
      opt("a", "Re-run the last run of the workflow on the pull request.", "Incorrect. The workflow never ran for this pull request, so there is nothing to re-run."),
      opt("b", "Remove `tests` from the required status checks of the ruleset.", "Incorrect. It weakens the check for every pull request."),
      opt("c", "Remove the `paths` filter, and skip the job with an `if` condition.", "Correct. A skipped job reports success, while a skipped workflow leaves the check pending."),
      opt("d", "Add `docs/**` to the `paths` filter of the workflow.", "Incorrect. The tests would run on every documentation change, which the filter was meant to avoid."),
  ],
  answer=["c"],
  explanation="A workflow skipped by a path or branch filter never reports, so its required check stays *Pending* and blocks the merge. A job skipped by an `if` condition reports *Success*. The safe fix keeps the workflow running and decides inside it whether the expensive job is needed.",
  takeaway="Required check *Pending* on a filtered PR → remove the `paths` filter and skip the job with `if`.",
  evidence=[LQ("Required checks ensure that certain conditions must be met", "M5U5"),
            dq("Associated checks stay in a \"Pending\" state and block merging", "checks-troubleshoot")]),

Q("x5-m5-up-to-date", "single", "D3", "M5U4", "analyse", also_units=["M5U3"], docs=["branch-protection", "rerun"],
  stem="Two agent pull requests in a repository named Repo1 passed all required checks. Both were tested against an old commit of `main`. After both were merged, the build of `main` failed.\n\n"
       "You need to prevent this problem from happening again. What should you do?",
  options=[
      opt("a", "Enable **Require branches to be up to date before merging** in the protection of `main`.", "Correct. Each pull request must be tested on the latest `main` before it merges."),
      opt("b", "Re-run the checks of each pull request just before merging it.", "Incorrect. A re-run uses the same commit, so it still tests the old `main`."),
      opt("c", "Require two approvals for every agent pull request.", "Incorrect. Reviewers cannot see an incompatibility that only the combined code shows."),
      opt("d", "Add a concurrency group to the CI workflow of `main`.", "Incorrect. It controls when runs execute, not what code they test."),
  ],
  answer=["a"],
  explanation="Checks validate the state that they ran on. When `main` moves, earlier results become stale context, and two changes that pass separately can fail together. Requiring branches to be up to date forces each pull request to be tested with the latest `main` before it merges.",
  takeaway="Stale check results → **Require branches to be up to date before merging**. A re-run reuses the same SHA.",
  evidence=[LQ("may require branches to be up to date before merging", "M5U4"),
            dq("Optionally, to ensure that pull requests are tested with the latest code on the protected branch, select Require branches to be up to date before merging.", "branch-protection"),
            dn("A re-run uses the same `GITHUB_SHA` (commit SHA) and `GITHUB_REF` (Git ref) of the original event that triggered the workflow run.", "rerun")]),

Q("x5-m5-sarif", "dropdown", "D4", "M5U5", "apply", docs=["upload-sarif"],
  stem="An agent's pull requests in a repository named Repo1 must be evaluated by a third-party security scanner. The scanner writes its results to `results.sarif`. The results must appear as code scanning alerts in GitHub.\n\n"
       "You need to complete the workflow. How should you complete the workflow?",
  template="permissions:\n  contents: read\n  [[perm]]: write\n\njobs:\n  scan:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v5\n      - run: ./scanner --format sarif --output results.sarif\n      - uses: [[action]]\n        with:\n          [[input]]: results.sarif\n",
  blanks={
      "perm": {"options": ["checks", "security-events", "statuses"], "answer": "security-events",
               "rationale": "Uploading code scanning results needs `security-events: write`."},
      "action": {"options": ["actions/upload-artifact@v4", "github/codeql-action/analyze@v4", "github/codeql-action/upload-sarif@v4"], "answer": "github/codeql-action/upload-sarif@v4",
                 "rationale": "`upload-sarif` sends a SARIF file from any tool to code scanning. `analyze` runs CodeQL, and `upload-artifact` only stores a file."},
      "input": {"options": ["file", "path", "sarif_file"], "answer": "sarif_file",
                "rationale": "`sarif_file` names the file or directory to upload."},
  },
  explanation="Security results become evaluation signals when they reach code scanning, where a ruleset can require them before merge. A third-party scanner reports through the `upload-sarif` action, and the job needs `security-events: write`.",
  takeaway="Third-party scanner → `security-events: write` + `github/codeql-action/upload-sarif` with `sarif_file`.",
  evidence=[LQ("Required checks ensure that certain conditions must be met", "M5U5"),
            dq("Your workflow will need to use the upload-sarif action, which is part of the github/codeql-action repository.", "upload-sarif"),
            dq("sarif_file, which configures the file or directory of SARIF files to be uploaded.", "upload-sarif")]),

# =====================================================================  M6 · Governance and guardrails
Q("x5-m6-split-deploy", "single", "D6", "M6U4", "evaluate", also_units=["M6U5"], docs=["environments"],
  stem="A workflow in a repository named Repo1 has one job. The job runs a coding agent that analyzes the code, and then it deploys to production with a secret named `PROD_KEY`. `PROD_KEY` is stored as a secret of an environment named `production`, which the job references.\n\n"
       "You need to make sure that the agent never runs with access to `PROD_KEY`. What should you do?",
  options=[
      opt("a", "Add required reviewers to the `production` environment, and keep one job.", "Incorrect. After the approval, the agent still runs in the same job, with the secret."),
      opt("b", "Split the job into an agent job without an environment and a deployment job that references `production`.", "Correct. Only the deployment job can read the secret."),
      opt("c", "Move `PROD_KEY` to a repository secret, and remove the environment from the job.", "Incorrect. The secret becomes available to more jobs, and the agent still has it."),
      opt("d", "Add an instruction to the agent's prompt that forbids reading environment variables.", "Incorrect. The secret is still in the agent's environment; an instruction does not remove it."),
  ],
  answer=["b"],
  explanation="Environment secrets are available only to jobs that reference the environment, and an environment protects a job, not a step. Separating the agent's analysis from the deployment keeps the credential away from the agent; required reviewers on the deployment job then add the human decision where the consequence is.",
  takeaway="Agent + production secret in one job → split the jobs. Reviewers on the environment do not remove the secret from the agent.",
  evidence=[LQ("Isolate workflows so high-risk jobs don't share permissions", "M6U5"),
            dq("Secrets stored in an environment are only available to workflow jobs that reference the environment.", "environments")]),

Q("x5-m6-self-review", "single", "D6", "M6U4", "apply", also_units=["M6U2"], docs=["manage-environments"],
  stem="An environment named `production` in a repository named Repo1 has two required reviewers, User1 and User2. User1 started a deployment workflow and then approved its deployment job.\n\n"
       "You need to ensure that the person who triggers a deployment cannot approve it. What should you do?",
  options=[
      opt("a", "Add a wait timer of 30 minutes to the `production` environment.", "Incorrect. It delays the job but anyone can still approve it."),
      opt("b", "Add a third required reviewer to the `production` environment.", "Incorrect. One approval is enough, so User1 could still approve."),
      opt("c", "Restrict deployments to the `main` branch.", "Incorrect. It limits which refs can deploy, not who approves."),
      opt("d", "Enable **Prevent self-review** for the `production` environment.", "Correct. Users who trigger a run cannot approve it."),
  ],
  answer=["d"],
  explanation="Human approval is a control only when the approver is independent of the actor. **Prevent self-review** stops the user who triggered the run from approving its protected job, so a second person must decide.",
  takeaway="Approver must differ from the person who triggers → **Prevent self-review**.",
  evidence=[LQ("High-risk plans require explicit human approval", "M6U2"),
            dq("to prevent users from approving workflows runs that they triggered, select Prevent self-review.", "manage-environments")]),

Q("x5-m6-hooks", "statements", "D6", "M6U3", "understand", also_units=["M2U7"], docs=["use-hooks"],
  stem="A policy states that Copilot cloud agent must never run `terraform destroy` in a repository named Repo1. You evaluate three ways to enforce the policy.\n\n" + STMT,
  items=[
      {"id": "s1", "statement": "Adding \"Never run terraform destroy\" to the repository custom instructions prevents the agent from running the command.", "answer": "no",
       "explanation": "An instruction guides the agent; it does not block a tool call."},
      {"id": "s2", "statement": "A `preToolUse` hook in a JSON file in `.github/hooks/` on the default branch can deny the command before it runs.", "answer": "yes",
       "explanation": "The cloud agent loads hooks from that folder on the default branch, and a `preToolUse` hook can return a deny decision."},
      {"id": "s3", "statement": "A hook in the `~/.copilot/hooks/` directory of a developer's computer applies to the sessions of Copilot cloud agent.", "answer": "no",
       "explanation": "User-level hooks affect Copilot CLI on that computer, not the cloud agent."},
  ],
  explanation="Blocking needs an enforceable control that runs before the action. For Copilot cloud agent, that is a `preToolUse` hook in `.github/hooks/*.json` on the default branch, which returns a deny decision. Instructions, logging hooks and banners inform; they do not stop execution.",
  takeaway="Block a command in the cloud agent → `preToolUse` hook in `.github/hooks/` on the default branch.",
  evidence=[LQ("Use enforceable hooks for blocking", "M6U3"),
            LQ("Pre-action hooks", "M2U7"),
            dq("Create a new NAME.json file (where NAME describes the purpose of the file) in the .github/hooks/ folder of your repository.", "use-hooks")]),

Q("x5-m6-oidc", "dropdown", "D6", "M6U5", "apply", docs=["oidc-azure"],
  stem="An agent's deployment workflow in a repository named Repo1 deploys to Azure. Long-lived credentials such as client secrets must not be stored in GitHub.\n\n"
       "You need to complete the job. How should you complete the job?",
  template="jobs:\n  deploy:\n    runs-on: ubuntu-latest\n    environment: production\n    permissions:\n      [[perm]]: write\n      contents: read\n    steps:\n      - uses: azure/login@v2\n        with:\n          [[credential]]: ${{ secrets.AZURE_CLIENT_ID }}\n          tenant-id: ${{ secrets.AZURE_TENANT_ID }}\n          subscription-id: ${{ secrets.AZURE_SUBSCRIPTION_ID }}\n",
  blanks={
      "perm": {"options": ["deployments", "id-token", "secrets"], "answer": "id-token",
               "rationale": "`id-token: write` lets the job request an OIDC token, which Azure exchanges for a short-lived access token."},
      "credential": {"options": ["client-id", "client-secret", "creds"], "answer": "client-id",
                     "rationale": "With OIDC, `azure/login` needs only identifiers: `client-id`, `tenant-id` and `subscription-id`. `client-secret` and `creds` are long-lived credentials."},
  },
  explanation="OpenID Connect replaces stored cloud credentials with a token that GitHub issues for each job and that the cloud provider trusts. The job needs `id-token: write`, and the login action receives only identifiers, which are not secret.",
  takeaway="No long-lived Azure secret → OIDC: `id-token: write` + `azure/login` with `client-id`, `tenant-id`, `subscription-id`.",
  evidence=[LQ("Isolate workflows so high-risk jobs don't share permissions", "M6U5"),
            dn("For OIDC with Azure, the job sets `id-token: write` and passes `client-id`, `tenant-id` and `subscription-id` to `azure/login`; no client secret is stored in GitHub.", "oidc-azure")]),

Q("x5-m6-history", "multiple", "D6", "M6U3", "apply", docs=["rules"], select=2,
  stem="A ruleset protects the `main` branch of a repository named Repo1. The governance policy states that nobody without bypass permission, including agents, may rewrite the history of `main` or delete the branch.\n\n"
       "You need to configure the ruleset. Which two rules should you enable? " + PART,
  options=[
      opt("a", "Restrict deletions", "Correct. Only users with bypass permission can delete the branch."),
      opt("b", "Require linear history", "Incorrect. It forbids merge commits but does not stop a force push."),
      opt("c", "Block force pushes", "Correct. Nobody without bypass permission can rewrite the branch history."),
      opt("d", "Require signed commits", "Incorrect. It verifies authorship, not changes to history."),
      opt("e", "Require a pull request before merging", "Incorrect. It routes changes through pull requests but does not stop deletion."),
  ],
  answer=["a", "c"],
  explanation="Each rule protects one thing. Force pushes rewrite history and deletions remove the branch, so each needs its own rule. Linear history, signed commits and pull requests are useful, but none of them stops either action.",
  takeaway="Protect history and the branch itself → **Block force pushes** + **Restrict deletions**.",
  evidence=[LQ("If the platform can't enforce it", "M6U3"),
            dq("If selected, only users with bypass permissions can delete branches or tags whose name matches the pattern you specify.", "rules"),
            dn("Block force pushes: prevent users with push access from force pushing to the targeted branches.", "rules")]),
]
