"""Case study · Tailspin Toys. Ten screens: D1 x2, D2 x2, D3 x1, D4 x2, D5 x2, D6 x1.
Each screen tests a Learn unit that the standalone questions of exam 4 do not cover as their main unit."""
from lib import Q, opt, lq, dq, dn, PART

SCENARIO = """### Overview

Tailspin Toys is an online retailer of model aircraft kits. Tailspin has a GitHub Enterprise Cloud organization named `tailspin`. Developers use GitHub Copilot cloud agent, Copilot CLI, and Visual Studio Code.

### Existing environment

Tailspin has a private repository named `checkout-api` that contains an ASP.NET Core service. The repository has the following configuration:

- Application code is in `src/`, infrastructure templates are in `infra/`, and workflows are in `.github/workflows/`. The versions of all NuGet packages are set in `Directory.Packages.props` at the root of the repository.
- The default branch is `main`. A ruleset named RS1 targets `main`. RS1 requires a pull request, one approving review, and a status check named `build-test`. The bypass list of RS1 is empty.
- The `CODEOWNERS` file contains one line: `* @tailspin/checkout-devs`.
- A workflow named **CI Validation** (`ci.yml`) runs for pull requests and reports the `build-test` check.
- A workflow named `deps-agent.yml` runs every night. It runs a dependency agent in Copilot CLI that updates `Directory.Packages.props`, and then it opens a pull request by running `gh pr create` with the `GITHUB_TOKEN`. The **Allow GitHub Actions to create and approve pull requests** setting is enabled.
- A refactoring agent opens pull requests that change code in `src/`.
- Agent workflows upload an artifact named `agent-report` for each run. Artifacts use the default retention period.
- A workflow named `scan.yml` runs a third-party dependency scanner. The scanner writes its results to a file named `results.sarif`.
- A workflow named `deploy.yml` deploys the service. Its `deploy` job reads a repository secret named `PAYMENTS_API_KEY`. An environment named `production` exists. It has no protection rules.
- Copilot cloud agent uses only the default GitHub MCP server.

### Problem statements

Tailspin identifies the following issues:

- The pull requests of the dependency agent show a banner, and their **CI Validation** runs wait until someone selects **Approve workflows to run**.
- Last week, a pull request of the refactoring agent changed `Directory.Packages.props` and `.github/workflows/ci.yml`. It conflicted with a pull request of the dependency agent, and only `@tailspin/checkout-devs` reviewed the change to the workflow.
- The results of the scanner appear only in the logs of `scan.yml`.
- An agent pull request was merged on December 3. During an incident review on December 7, the `agent-report` artifact of its workflow run was missing.
- Issue #198 asked Copilot cloud agent to cache prices in memory, and the agent opened pull request #240. Yesterday, the team decided to use Azure Cache for Redis instead. Copilot Memory holds a repository fact that says prices are cached in memory.
- A product manager plans to assign issue #212 to Copilot cloud agent today. The issue contains one sentence: "Make checkout faster."

### Planned changes

Tailspin plans to implement the following changes:

- Add a workflow named `security-validate.yml` that runs security validation on the code that **CI Validation** has tested.
- Let Copilot cloud agent read issues and pull requests in a repository named `inventory-api` while it works in `checkout-api`.

### Technical requirements

Tailspin identifies the following technical requirements:

- Changes to `.github/workflows/` and `infra/` must be approved by the `@tailspin/platform` team before they are merged.
- Reviewers must be able to verify every task that an agent completes autonomously.
- **CI Validation** must run on the pull requests of the dependency agent without a person approving the runs. The pull requests must still require an approving review.
- Copilot cloud agent must have read-only access to GitHub data outside `checkout-api`, limited to the repositories that it needs.
- After a change of direction, agents must not continue from decisions that are no longer valid.
- The results of the scanner must appear as code scanning alerts in `checkout-api`.
- When agent evidence is missing, the team must be able to find out who removed it.
- Security validation must run only when **CI Validation** succeeds.
- The dependency agent and the refactoring agent must keep working in parallel without changing the same files.
- `PAYMENTS_API_KEY` must be available only to the production deployment job, and only after a member of `@tailspin/release-managers` approves the deployment.
"""

SUBS = [

# ---------------- D1
Q("c1", "multiple", "D1", "M2U5", "apply", select=2, also_units=["M2U2"], docs=["codeowners", "rules"],
  stem="You need to meet the technical requirement for changes to `.github/workflows/` and `infra/`. Which two actions should you perform? " + PART,
  options=[
      opt("a", "Add `/.github/workflows/ @tailspin/platform` and `/infra/ @tailspin/platform` to the `CODEOWNERS` file.", "Correct. The platform team becomes the owner of those paths and is requested for review automatically."),
      opt("b", "Enable **Require review from Code Owners** in RS1.", "Correct. Without this rule, the review of a code owner is requested but not required."),
      opt("c", "Add the `@tailspin/platform` team to the bypass list of RS1.", "Incorrect. A bypass list lets the team skip the rules; it does not require its approval."),
      opt("d", "Add an instruction to the agents' custom instructions that asks them to request a review from `@tailspin/platform`.", "Incorrect. Instructions are guidance, not enforcement."),
      opt("e", "Increase the required approving reviews of RS1 to two.", "Incorrect. Any two reviewers could approve, including two members of `@tailspin/checkout-devs`."),
  ],
  answer=["a", "b"],
  explanation="Pull requests are enforcement mechanisms, and CODEOWNERS routes changes to sensitive paths to the right reviewers. The owners are requested for review automatically when a pull request changes their paths, and with **Require review from Code Owners** in the ruleset, the pull request cannot merge until one of them approves. Together they ensure that a changeset that affects high-risk paths cannot be merged without the right experts.",
  takeaway="Sensitive paths → CODEOWNERS entry for the owning team + Require review from Code Owners in the ruleset.",
  evidence=[lq("CODEOWNERS ensures that changes to sensitive areas go to the right reviewers automatically.", "M2U5"),
            lq("This ensures that a plan and changeset affecting high-risk paths can't be merged without visibility from the right experts (when combined with required review policies).", "M2U5"),
            dq("Code owners are automatically requested for review when someone opens a pull request that modifies code that they own.", "codeowners"),
            dq("any pull request that modifies content with a code owner must be approved by that code owner before the pull request can be merged into the protected branch.", "rules")]),

Q("c2", "single", "D1", "M6U7", "apply", also_units=["M2U3"],
  stem="You need to decide how to handle issue #212 before it is assigned to Copilot cloud agent. What should you do?",
  options=[
      opt("a", "Assign the issue as it is, because reviewers will judge the pull request that the agent opens.", "Incorrect. Ambiguity becomes execution risk before any review."),
      opt("b", "Add acceptance criteria, constraints and non-goals, the paths in scope, and the validation and rollout expectations; do not assign it if they cannot be defined precisely.", "Correct. A task that cannot be defined precisely should not be executed autonomously."),
      opt("c", "Assign the issue, and add a custom instruction that tells the agent to choose its own acceptance criteria and list them in the pull request.", "Incorrect. The agent would define its own success."),
      opt("d", "Assign the issue to two agents in parallel, and keep the pull request that improves the response time the most.", "Incorrect. Parallel guesses multiply the ambiguity."),
  ],
  answer=["b"],
  explanation="Ambiguity must be addressed before it becomes execution risk. Before work is assigned to an agent, the task is defined with acceptance criteria, constraints and non-goals, specified files or paths, and validation and rollout expectations. If a task cannot be defined that precisely, it should not be executed autonomously.",
  takeaway="Before assigning: criteria, constraints, non-goals, paths, validation and rollout. Not definable → not autonomous.",
  evidence=[lq("Ambiguity must be addressed before it becomes execution risk.", "M6U7"),
            lq("Before assigning work to an agent, tasks should be clearly defined with acceptance criteria, constraints and non-goals, specified files or paths, and clear validation and rollout expectations.", "M6U7"),
            lq("If a task can't be defined precisely, it shouldn't be executed autonomously.", "M6U7")]),

# ---------------- D2
Q("c3", "single", "D2", "M3U2", "apply", docs=["github-token"],
  stem="You need to meet the technical requirement for the **CI Validation** runs on the pull requests of the dependency agent. What should you do?",
  options=[
      opt("a", "Add `pull-requests: write` to the permissions of `deps-agent.yml`.", "Incorrect. The workflow can already open the pull request; the permission does not change how runs start."),
      opt("b", "Change the trigger of `ci.yml` from `pull_request` to `pull_request_target`.", "Incorrect. That runs workflows in the context of the base branch and does not address the token."),
      opt("c", "Open the pull requests with a GitHub App installation access token instead of the `GITHUB_TOKEN`.", "Correct. Runs from pull requests opened with an app token do not wait for approval."),
      opt("d", "Ask a member of `@tailspin/checkout-devs` to approve the runs every morning.", "Incorrect. The requirement says that no person approves the runs."),
  ],
  answer=["c"],
  explanation="Agents authenticate to GitHub with a personal access token, a GitHub App token or the `GITHUB_TOKEN`, and the choice changes what happens next. When a workflow uses the `GITHUB_TOKEN` to create or update a pull request, the resulting `pull_request` runs start in an approval-required state, which prevents recursive runs. To run CI without that approval, the pull request is created with a GitHub App installation access token. The token type does not change the review rules: required reviews still apply.",
  takeaway="PR opened with `GITHUB_TOKEN` → its runs need approval. Use a GitHub App token to open it.",
  evidence=[lq("All API requests must be authenticated using tokens such as personal access tokens, GitHub App tokens, or the GITHUB\\_TOKEN provided in workflows.", "M3U2"),
            dq("when a workflow using `GITHUB_TOKEN` creates or updates a pull request, the resulting `pull_request` event creates workflow runs in an **approval-required** state.", "github-token"),
            dq("If you need workflow runs from workflow-created pull requests to execute without requiring approval,", "github-token"),
            dn("The note continues: use a GitHub App installation access token or a personal access token instead of the `GITHUB_TOKEN` when creating or updating the pull request.", "github-token")]),

Q("c4", "dropdown", "D2", "M3U3", "apply", also_units=["M2U7"], docs=["mcp-config"],
  stem="You need to configure the MCP servers of Copilot cloud agent in `checkout-api` to meet the technical requirement for access outside `checkout-api`. You will use a fine-grained personal access token that has read-only access to `checkout-api` and `inventory-api`. How should you complete the configuration?",
  template="// Repository settings > Copilot > MCP servers\n{\n  \"mcpServers\": {\n    \"github-mcp-server\": {\n      \"type\": \"http\",\n      \"url\": \"[[url]]\",\n      \"tools\": [\"*\"],\n      \"headers\": {\n        \"[[header]]\": \"repos,issues,pull_requests\"\n      }\n    }\n  }\n}\n\n// Agents secret that holds the token: [[secret]]\n",
  blanks={
      "url": {"options": ["https://api.github.com/graphql", "https://api.githubcopilot.com/mcp", "https://api.githubcopilot.com/mcp/readonly"], "answer": "https://api.githubcopilot.com/mcp/readonly",
              "rationale": "The `/readonly` endpoint exposes only read-only tools. Removing `/readonly` enables wider access."},
      "header": {"options": ["Authorization", "X-GitHub-Api-Version", "X-MCP-Toolsets"], "answer": "X-MCP-Toolsets",
                 "rationale": "`X-MCP-Toolsets` selects the toolsets that the server includes."},
      "secret": {"options": ["COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"], "answer": "COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN",
                 "rationale": "The personal access token is stored as an Agents secret with this name."},
  },
  explanation="The default GitHub MCP server of Copilot cloud agent has read-only access to the current repository only. For data outside it, you configure the remote GitHub MCP server with a personal access token that has wider access, stored as an Agents secret named `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`. The `/readonly` URL keeps the tools read-only, `X-MCP-Toolsets` narrows the toolsets, and a fine-grained token limits access to the repositories that the agent needs.",
  takeaway="Cloud agent, GitHub data beyond the repo: `/mcp/readonly` + `X-MCP-Toolsets` + PAT in `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`.",
  evidence=[lq("The GitHub MCP server is one example. It connects AI clients to GitHub capabilities such as repositories, issues, and pull requests.", "M3U3"),
            lq("Use read-only toolsets for planning and review agents.", "M2U7"),
            dq("connects to {% data variables.product.github %} with a specially scoped token that only has read-only access to the current repository.", "mcp-config"),
            dq("\"url\": \"https://api.githubcopilot.com/mcp/readonly\",", "mcp-config"),
            dq("Then, use the \"X-MCP-Toolsets\" header to specify which toolsets you'd like to include.", "mcp-config"),
            dq("add a secret called `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN` with your", "mcp-config")]),

# ---------------- D3
Q("c5", "multiple", "D3", "M5U3", "apply", select=2, also_units=["M5U2"], docs=["memory"],
  stem="You need to ensure that Copilot cloud agent continues pull request #240 from the new decision about the price cache. Which two actions should you perform? " + PART,
  options=[
      opt("a", "Rewrite the description of pull request #240 to document the change to Azure Cache for Redis before the agent continues.", "Correct. A reset rule: the pull request records the new direction before work continues."),
      opt("b", "Delete the outdated repository fact from the Copilot Memory list in the repository settings.", "Correct. A memory that should not be used again is deleted explicitly."),
      opt("c", "Wait until the outdated fact expires, because Copilot Memory deletes facts after a period without use.", "Incorrect. The fact can be used until it expires, and expiry can take months."),
      opt("d", "Re-run the last workflow run of pull request #240, so that the agent reads the latest state.", "Incorrect. A re-run repeats the old validation; it records no decision."),
      opt("e", "Add a comment at the end of issue #198, and keep the description of pull request #240 unchanged.", "Incorrect. The pull request, where state is tracked, would still describe the old approach."),
  ],
  answer=["a", "b"],
  explanation="Memory needs reset rules for when requirements change or a new implementation approach is chosen: the pull request description is updated or rewritten, or the pull request is recreated, and the new direction is documented before work continues. Copilot may downvote a fact that its citations no longer support, but that is its own judgment, not a guarantee, and expiry takes weeks, so a memory that should not be used again is deleted explicitly in the repository settings.",
  takeaway="Change of direction → rewrite the PR description first; delete outdated Copilot Memory facts explicitly.",
  evidence=[lq("A new implementation approach is chosen", "M5U3"),
            lq("Update or rewrite the pull request description", "M5U3"),
            lq("Clearly document the new direction before continuing", "M5U3"),
            dq("you should explicitly delete it from the repository settings (for a repository fact)", "memory"),
            dq("The default expiry period is 90 days.", "memory")]),

# ---------------- D4
Q("c6", "dropdown", "D4", "M5U5", "apply", docs=["upload-sarif"],
  stem="You need to change `scan.yml` to meet the technical requirement for the results of the scanner. How should you complete the job?",
  template="jobs:\n  scan:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: read\n      [[perm]]: write\n    steps:\n      - uses: actions/checkout@v5\n      - name: Run the dependency scanner\n        run: ./tools/dep-scan.sh --output results.sarif\n      - uses: [[action]]\n        with:\n          [[input]]: results.sarif\n",
  blanks={
      "perm": {"options": ["checks", "pull-requests", "security-events"], "answer": "security-events",
               "rationale": "Uploading SARIF results requires `security-events: write`."},
      "action": {"options": ["actions/upload-artifact@v4", "github/codeql-action/analyze@v4", "github/codeql-action/upload-sarif@v4"], "answer": "github/codeql-action/upload-sarif@v4",
                 "rationale": "The `upload-sarif` action of the `github/codeql-action` repository uploads third-party SARIF results. An artifact upload stores the file but creates no alerts."},
      "input": {"options": ["category", "path", "sarif_file"], "answer": "sarif_file",
                "rationale": "`sarif_file` names the file or directory to upload. `category` is optional and labels the analysis."},
  },
  explanation="Evaluation should include security checks, and security results should be reviewed in the pull request. Any tool that writes SARIF can feed code scanning: the `upload-sarif` action of `github/codeql-action` uploads the file named in `sarif_file`, and the job needs `security-events: write`. The results then appear as code scanning alerts, which a ruleset can also enforce.",
  takeaway="Third-party SARIF → `github/codeql-action/upload-sarif` + `sarif_file` + `security-events: write`.",
  evidence=[lq("Evaluation should include security checks to prevent unsafe changes.", "M5U5"),
            lq("Review security results in the pull request", "M5U5"),
            dq("Your workflow will need to use the `upload-sarif` action, which is part of the `github/codeql-action` repository.", "upload-sarif"),
            dq("`sarif_file`, which configures the file or directory of SARIF files to be uploaded.", "upload-sarif"),
            dq("security-events: write", "upload-sarif")]),

Q("c7", "single", "D4", "M4U6", "analyse", docs=["audit-log"],
  stem="You need to find out who removed the `agent-report` artifact of the pull request that was merged on December 3. What should you do?",
  options=[
      opt("a", "Re-run the workflow run of the pull request, and compare the new `agent-report` artifact with the logs.", "Incorrect. A re-run produces new evidence; it does not show what happened to the old artifact."),
      opt("b", "Increase the artifact retention period of `checkout-api`, and check the run again.", "Incorrect. Retention does not restore a deleted artifact, and the default period had not ended."),
      opt("c", "Search the audit log of the `tailspin` organization for `action:artifact.destroy`.", "Correct. The event shows who deleted an artifact, when, and in which repository."),
      opt("d", "Read the logs of the workflow run, which list every change to the run's artifacts.", "Incorrect. The run logs end when the run ends; they do not record a later deletion."),
  ],
  answer=["c"],
  explanation="Workflow artifacts are the primary evidence source for post-hoc analysis of agent behavior. An artifact that disappears before its retention period ends was deleted. When artifacts are unexpectedly missing, the organization audit log reveals deletions: the `artifact.destroy` event shows who deleted an artifact, when, and the affected repository.",
  takeaway="Missing artifact → organization audit log, `action:artifact.destroy`.",
  evidence=[lq("When investigating agent behavior after a workflow run, workflow artifacts are the primary evidence source-even if live logs are incomplete.", "M4U6"),
            lq("If workflow artifacts (output files) are unexpectedly missing, GitHub audit logging reveals deletions.", "M4U6"),
            lq("This event shows who deleted an artifact, when, and the affected repository.", "M4U6"),
            dn("The organization audit log events include `artifact.destroy`: a workflow run artifact was manually deleted.", "audit-log")]),

# ---------------- D5
Q("c8", "dropdown", "D5", "M4U3", "apply", docs=["events"],
  stem="You need to create `security-validate.yml` to meet the technical requirement for security validation. How should you complete the workflow?",
  template="name: Security Validation\non:\n  [[event]]:\n    workflows: [CI Validation]\n    types:\n      - [[type]]\njobs:\n  validate:\n    runs-on: ubuntu-latest\n    if: ${{ github.event.workflow_run.[[prop]] == 'success' }}\n    steps:\n      - run: ./scripts/security-validate.sh\n",
  blanks={
      "event": {"options": ["pull_request", "workflow_call", "workflow_run"], "answer": "workflow_run",
                "rationale": "`workflow_run` starts a workflow when another workflow is requested or completes."},
      "type": {"options": ["completed", "in_progress", "requested"], "answer": "completed",
               "rationale": "Validation must follow the end of **CI Validation**, so the type is `completed`."},
      "prop": {"options": ["conclusion", "event", "status"], "answer": "conclusion",
               "rationale": "The run starts whatever the result, so the job checks `github.event.workflow_run.conclusion`."},
  },
  explanation="Sequential orchestration is used when one agent's output must be validated before the next step proceeds, and it is expressed through workflow events. A `workflow_run` trigger with the `completed` type runs the validation after the named workflow ends. Because the run is triggered whatever the conclusion of the previous workflow, the job checks that the conclusion is `success`.",
  takeaway="Run after another workflow: `on: workflow_run`, `types: [completed]`, `if: github.event.workflow_run.conclusion == 'success'`.",
  evidence=[lq("Use this pattern when one agent's output must be validated before another step can proceed.", "M4U3"),
            lq("Use sequential orchestration when outputs depend on prior steps.", "M4U3"),
            dq("It allows you to execute a workflow based on execution or completion of another workflow.", "events"),
            dq("A workflow run is triggered regardless of the conclusion of the previous workflow.", "events"),
            dq("you can use a conditional with the `github.event.workflow_run.conclusion` property.", "events")]),

Q("c9", "single", "D5", "M4U2", "apply", also_units=["M4U3"],
  stem="You need to meet the technical requirement for the dependency agent and the refactoring agent. What should you do?",
  options=[
      opt("a", "Put the workflows of both agents in one concurrency group, so that only one of them runs at a time.", "Incorrect. That serializes the agents and breaks the parallel requirement."),
      opt("b", "Replace both agents with one general-purpose agent that handles dependencies and refactoring.", "Incorrect. A general developer across the repository is the pattern that causes collisions."),
      opt("c", "Let both agents change any file, and merge whichever pull request passes its checks first.", "Incorrect. Timing would decide, and the collisions would continue."),
      opt("d", "Limit the refactoring agent to `src/`, with no changes to dependency manifests, lock files, or workflows.", "Correct. Narrow, enforceable scopes prevent overlap, so both agents can run in parallel."),
  ],
  answer=["d"],
  explanation="Multi-agent failures are often predictable: when responsibilities overlap, the system produces duplicated work and conflicting pull requests. Each agent gets a narrow role limited by path and artifact type: the dependency agent changes dependency manifests and lock files, and the refactoring agent changes `src/` but not manifests, lock files or workflows. Isolated paths are also what makes parallel orchestration safe.",
  takeaway="Parallel agents need non-overlapping scopes: dependency agent → manifests; refactoring agent → `src/` only.",
  evidence=[lq("When responsibilities overlap, the system produces duplicated work, conflicting pull requests, and unclear ownership.", "M4U2"),
            lq("The refactoring agent may modify `src/` but should not modify dependency manifests, lockfiles, or workflows.", "M4U2"),
            lq("Parallel orchestration is appropriate when scope boundaries prevent overlap.", "M4U3")]),

# ---------------- D6
Q("c10", "multiple", "D6", "M6U5", "apply", select=2, also_units=["M2U6"], docs=["environments"],
  stem="You need to meet the technical requirement for `PAYMENTS_API_KEY`. Which two actions should you perform? " + PART,
  options=[
      opt("a", "Store the key as a secret of the `production` environment, and reference the environment in the `deploy` job.", "Correct. Environment secrets are available only to jobs that reference the environment."),
      opt("b", "Add `@tailspin/release-managers` as required reviewers of the `production` environment.", "Correct. The job cannot read the secret until a required reviewer approves it."),
      opt("c", "Set `permissions: contents: read` in every agent workflow.", "Incorrect. Token permissions do not control which jobs can read secrets."),
      opt("d", "Add an instruction to every agent profile that forbids reading `PAYMENTS_API_KEY`.", "Incorrect. Instructions are not access control."),
      opt("e", "Move the key to an organization secret that is available to `checkout-api` only.", "Incorrect. Every workflow in the repository could still read it."),
  ],
  answer=["a", "b"],
  explanation="Least privilege covers secrets as well as token permissions, and secrets are restricted by using environments. A secret stored in an environment is available only to jobs that reference the environment, and when the environment has required reviewers, the job cannot access the secret until one of them approves. Agents can prepare a deployment, but they cannot execute it on their own.",
  takeaway="Secret for one job, after approval → environment secret + required reviewers on that environment.",
  evidence=[lq("Restrict secrets access using environments", "M6U5"),
            lq("Permissions define the true boundary of agent power.", "M6U5"),
            dq("Secrets stored in an environment are only available to workflow jobs that reference the environment.", "environments"),
            dq("If the environment requires approval, a job cannot access environment secrets until one of the required reviewers approves it.", "environments")]),
]

CASE = {"id": "x4-case-tailspin", "type": "case", "domain": "D1", "title": "Case study: Tailspin Toys", "scenario": SCENARIO, "questions": SUBS}
