"""Case study · Fabrikam, Inc. Ten screens: D1 x2, D2 x2, D3 x2, D4 x2, D5 x1, D6 x1."""
from lib import Q, opt, lq, dq, dn, PART, YESNO

SCENARIO = """### Overview

Fabrikam, Inc. is an insurance company that develops a claims processing platform. Fabrikam has a GitHub organization named Fabrikam. Developers use GitHub Copilot cloud agent, Copilot CLI, and Visual Studio Code.

### Existing environment

Fabrikam has a private repository named `claims-api` that contains an ASP.NET Core service. Pull requests in `claims-api` come only from branches in the same repository. The repository has the following configuration:

- The default branch is `main`. A ruleset named RS1 targets `main`. RS1 requires a pull request, one approving review, and a status check named `build-test`. The bypass list of RS1 contains a GitHub App named `fabrikam-release-bot`.
- A release agent uses the `fabrikam-release-bot` app to open pull requests that bump the version and update `CHANGELOG.md`. The release agent merges its own pull requests.
- A workflow named `auto-approve.yml` uses the `GITHUB_TOKEN` to approve each pull request that the release agent opens. No other workflow uses the `GITHUB_TOKEN` to create or approve pull requests.
- A workflow named `ci.yml` runs for pull requests and reports the `build-test` check, which builds the solution and runs the unit tests. The workflow uploads the full test output, about 3 GB of logs and binaries per run, as an artifact named `test-output`. Artifacts use the default retention period.
- A documentation agent maintains `docs/` and the XML documentation comments in `src/`. A refactoring agent works in `src/`.
- An environment named `production` has required reviewers.
- A workflow named `format.yml` runs a formatting agent for pull requests. The workflow contains the following lines.

```yaml
on:
  pull_request:

jobs:
  format:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v5
      - run: ./scripts/format-agent.sh
      - run: |
          git config user.name "format-agent"
          git config user.email "format-agent@users.noreply.github.com"
          git commit -am "Apply formatting"
          git push
```

The last step of `format.yml` fails with the following message.

```text
fatal: You are not currently on a branch.
```

### Problem statements

Fabrikam identifies the following issues:

- Last month, a pull request from Copilot cloud agent changed the premium calculation in `src/Premiums/`. The `build-test` check passed, and a developer approved the pull request. After the deployment, the premiums of some policies were wrong. No unit test exercises the changed calculation. After the incident, a team lead stated that the agent is responsible for the regression, because the agent wrote the code.
- Last week, the release agent merged a pull request in which the `build-test` check had failed.
- A developer started a task in Copilot CLI and rejected an approach that uses a distributed cache. Later, the developer continued the task by assigning an issue to Copilot cloud agent, which implemented the rejected approach. The decision existed only in the CLI session.
- The documentation agent and the refactoring agent often open pull requests that change the same files in `src/` and block each other.
- The artifact storage of the Fabrikam organization reached its limit.

### Planned changes

Fabrikam plans to implement the following changes:

- Let developers continue tasks across Copilot CLI, Visual Studio Code, and Copilot cloud agent.
- Upload a test report for each run of `ci.yml`.
- Introduce a governance review on a weekly, monthly, and quarterly cadence.

### Technical requirements

Fabrikam identifies the following technical requirements:

- Agents must not be able to merge a pull request that fails a required check or lacks an approval.
- Only people can approve pull requests in `claims-api`. Workflows must not be able to approve pull requests.
- The formatting agent must commit its fixes to the branch of the pull request. The `GITHUB_TOKEN` of `format.yml` must have only the permissions that the workflow needs.
- Decisions about a task must be available to every tool and environment that continues the task.
- The documentation agent and the refactoring agent must keep working in parallel.
- The test report of each run of `ci.yml` must be uploaded, including the runs in which tests fail, and it must be kept for 30 days.
"""

SUBS = [

Q("c1", "single", "D1", "M1U5", "apply",
  stem="You need to respond to the statement of the team lead about the premium regression. Which statement describes who is accountable for the regression?",
  options=[
      opt("a", "The people and teams who defined the task, set the permissions, configured the controls, and approved the change", "Correct. Responsibility does not move with execution. The agent participated in the work, but people own the task, the controls and the approval."),
      opt("b", "The agent, because it wrote the code and its commits identify Copilot as the author", "Incorrect. Attribution of the commits shows who performed the work, not who owns the outcome."),
      opt("c", "Only the developer who approved the pull request, because the review was the last control", "Incorrect. The approver is accountable, but so are the people who defined the task, set the permissions and chose the controls."),
      opt("d", "GitHub, because Copilot cloud agent runs on infrastructure that GitHub operates", "Incorrect. The platform executes the agent. It does not own the outcome of a change that Fabrikam accepted."),
  ],
  answer=["a"],
  explanation="Agentic systems change who performs the work, but not who owns the outcome. The accountable parties are the people and teams who defined the task, set the permissions, chose and configured the controls, and approved the change. In this incident, that includes the gaps in those controls: a check that did not cover the risk, and an approval without the right owners.",
  takeaway="The agent performs; people own. Accountability = task definition, permissions, controls, approval.",
  evidence=[lq("Agentic systems may execute work, but humans remain accountable for outcomes and for the controls that govern execution.", "M1U5"),
            lq("Defined the task", "M1U5"),
            lq("Set permissions", "M1U5"),
            lq("Choose and configured controls", "M1U5"),
            lq("Approved the resulting change", "M1U5"),
            lq("Agentic systems change who performs work, but not who owns outcomes.", "M1U5")]),

Q("c2", "single", "D1", "M2U5", "apply", also_units=["M1U4", "M6U7"],
  stem="You need to resolve the issue with the release agent and meet the related technical requirement. What should you do?",
  options=[
      opt("a", "Add an instruction to the release agent that it must merge only after `build-test` passes.", "Incorrect. An instruction is guidance. The bypass permission still lets the agent merge a failing change."),
      opt("b", "Change RS1 so that it requires two approving reviews instead of one.", "Incorrect. A bypass actor is not subject to the review requirement, whatever its number."),
      opt("c", "Remove `fabrikam-release-bot` from the bypass list of RS1.", "Correct. Without the bypass, the pull requests of the release agent must pass `build-test` and get an approval like any other change."),
      opt("d", "Add `CHANGELOG.md` to CODEOWNERS, with the release team as the owner.", "Incorrect. Code owner review is part of the rules that the bypass skips."),
  ],
  answer=["c"],
  explanation="Pull requests are enforcement mechanisms only when nobody can skip them. An agent identity on the bypass list can merge without the required check and without a review, so the architecture loses its main safety mechanism. That is a workflow design failure, not a model problem. Removing the bypass puts the release agent under the same rules as every other contributor; if version bumps should merge without someone waiting, auto-merge can merge them after the rules are met.",
  takeaway="Never put an agent on a bypass list. An agent that can skip checks or reviews has no gate.",
  evidence=[lq("If an agent can bypass required checks or merge without reviews, the architecture loses its primary safety mechanisms. This is less a model problem and more a workflow design failure.", "M2U5"),
            lq("Pull requests aren't just collaboration tools-they are enforcement mechanisms.", "M2U5"),
            lq("Rulesets / branch protection | Centralized branch policy | Prevents unsafe merges and enforces consistent guardrails", "M1U4"),
            lq("Blocks merging until policy requirements are satisfied (when configured)", "M1U4"),
            lq("Bypass paths exist | direct push to main, disabled checks | policy can be skipped", "M6U7")]),

Q("c3", "dropdown", "D2", "M3U4", "apply", docs=["contexts", "events", "github-token"],
  stem="You need to modify `format.yml` to meet the technical requirements. How should you complete the workflow?",
  template="on:\n  pull_request:\n\njobs:\n  format:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: [[perm]]\n    steps:\n      - uses: actions/checkout@v5\n        with:\n          ref: ${{ [[ref]] }}\n"
           "      - run: ./scripts/format-agent.sh\n      - run: |\n          git config user.name \"format-agent\"\n          git config user.email \"format-agent@users.noreply.github.com\"\n          git commit -am \"Apply formatting\"\n          git push\n",
  blanks={
      "perm": {"options": ["none", "read", "write"], "answer": "write",
               "rationale": "Pushing a commit needs write access to the contents. `read` is enough only to check out the code."},
      "ref": {"options": ["github.base_ref", "github.head_ref", "github.ref"], "answer": "github.head_ref",
              "rationale": "`github.head_ref` is the source branch of the pull request. For `pull_request`, `github.ref` is the merge ref `refs/pull/N/merge`, which checks out a detached commit, and `github.base_ref` is the target branch."},
  },
  explanation="For a `pull_request` event, the workflow checks out the merge commit of the pull request, not a branch, which is why `git push` fails. In CI, the workflow determines the branch on which the agent works, so the workflow must check out the source branch of the pull request. The agent then needs write access to the contents to push its commit, and nothing more. One consequence to plan for: `ci.yml` does not run automatically on a commit that the `GITHUB_TOKEN` pushes. On GitHub.com, the run for the updated pull request waits until a user with write access selects **Approve workflows to run**.",
  takeaway="Agent that commits to the PR branch on `pull_request`: `ref: ${{ github.head_ref }}` + `contents: write`.",
  evidence=[lq("When used in workflows (CI):", "M3U4"),
            lq("The workflow determines the branch", "M3U4"),
            lq("Permissions should always be explicitly defined and minimized.", "M3U4"),
            dq("The `head_ref` or source branch of the pull request in a workflow run.", "contexts"),
            dq("PR merge branch `refs/pull/PULL_REQUEST_NUMBER/merge`", "events"),
            dq("events triggered by the `GITHUB_TOKEN` will not create a new workflow run", "github-token"),
            dq("the resulting `pull_request` event creates workflow runs in an **approval-required** state.", "github-token")]),

Q("c4", "single", "D2", "M3U5", "apply", docs=["actions-settings"],
  stem="You need to meet the technical requirement for approvals by workflows. What should you do?",
  options=[
      opt("a", "Delete `auto-approve.yml` from the default branch of `claims-api`.", "Incorrect. Any user with write access could add another workflow that approves with the `GITHUB_TOKEN`."),
      opt("b", "Add `permissions: pull-requests: read` to the job in `auto-approve.yml`.", "Incorrect. The workflow file can be changed again, and other workflows are not affected."),
      opt("c", "Increase the number of approving reviews that RS1 requires from one to two.", "Incorrect. The approval of the workflow would still count as one of the two."),
      opt("d", "In the Actions settings of `claims-api`, clear **Allow GitHub Actions to create and approve pull requests**.", "Correct. The setting controls whether the `GITHUB_TOKEN` can create and approve pull requests, for every workflow in the repository."),
  ],
  answer=["d"],
  explanation="Repository and organization settings control what workflows can do, including what the `GITHUB_TOKEN` is permitted to do. A setting applies to every workflow, while a change to one workflow file applies only until someone edits or adds a file. Because no other workflow uses the `GITHUB_TOKEN` to create pull requests, clearing the setting breaks nothing else and leaves approvals to people.",
  takeaway="Stop workflows from approving pull requests: clear **Allow GitHub Actions to create and approve pull requests**.",
  evidence=[lq("Repository and organization settings can control:", "M3U5"),
            lq("What the GITHUB_TOKEN is permitted to do", "M3U5"),
            lq("These controls limit what the agent can execute through workflows.", "M3U5"),
            dq("setting to configure whether `GITHUB_TOKEN` can create and approve pull requests.", "actions-settings")]),

Q("c5", "single", "D3", "M5U3", "apply", also_units=["M5U4"],
  stem="You need to resolve the issue with the rejected approach and meet the related technical requirement. What should you do?",
  options=[
      opt("a", "Paste the transcript of the CLI session into the prompt of each new session that continues the task.", "Incorrect. Copied context drifts and is lost as soon as someone forgets to paste it."),
      opt("b", "Record the plan and each decision in the pull request description, update it, and link commits and runs.", "Correct. The pull request is the state anchor that every tool and environment can read."),
      opt("c", "Ask Copilot to store the decision as a user-level preference, so that it applies in every session.", "Incorrect. A preference follows one person, and it is applied by judgment. A task decision belongs to the task."),
      opt("d", "Keep a decision log in a local file on the computer of the developer who owns the task.", "Incorrect. A local file is invisible to Copilot cloud agent and to other developers."),
  ],
  answer=["b"],
  explanation="Continuity across tools comes from durable references, not from copied context. The pull request is the central place to track state: it holds the current plan, is updated when decisions change, and references the commits and workflow runs. A cloud agent session, a CLI session and an IDE all read the same pull request, so a rejected approach stays rejected.",
  takeaway="Decisions live in the pull request description, updated as they change. Not in chat history, prompts or local files.",
  evidence=[lq("Pull requests are the central place to track state during agent workflows.", "M5U3"),
            lq("Update the description when decisions change", "M5U3"),
            lq("Reference commits and workflow runs directly in the PR", "M5U3"),
            lq("Agent state should be shared using durable references, not copied context.", "M5U4"),
            lq("Avoid storing critical information only in prompts or chat history", "M5U4")]),

Q("c6", "multiple", "D3", "M5U3", "apply", also_units=["M6U6"], select=2,
  stem="You need to reduce the artifact storage that `claims-api` uses, now and in the future, without losing the test evidence that reviewers need. Which two actions should you perform? " + PART,
  options=[
      opt("a", "Replace the upload of the full test output with an upload of the test report.", "Correct. Future runs no longer store large, redundant output, and the evidence that reviewers need is kept."),
      opt("b", "Delete the existing `test-output` artifacts that are no longer needed.", "Correct. Pruning frees the storage now. Deleted artifacts cannot be restored, so delete only what is no longer needed."),
      opt("c", "Set the artifact retention period of `claims-api` to the maximum of 400 days.", "Incorrect. Longer retention increases the storage that the artifacts use."),
      opt("d", "Commit the test output to a branch named `test-output` in `claims-api`.", "Incorrect. That moves the large output into the repository instead of removing it."),
      opt("e", "Stop uploading artifacts for the pull requests that agents open.", "Incorrect. Without evidence, the agent's work cannot be audited. Missing evidence is a failure."),
  ],
  answer=["a", "b"],
  explanation="Memory in artifacts must be maintained. Pruning removes outdated or unnecessary artifacts now, and avoiding large or redundant outputs keeps the problem from returning. Evidence still matters: the goal is to keep what reviewers and auditors need, not to stop producing it.",
  takeaway="Storage full: delete what nobody needs (pruning) and stop storing large, redundant output. Keep the evidence.",
  evidence=[lq("Avoid storing large or redundant outputs", "M5U3"),
            lq("Delete workflow artifacts manually from the Actions tab", "M5U3"),
            lq("GitHub allows manual deletion of artifacts, and deleted artifacts cannot be restored", "M5U3"),
            lq("Treat missing evidence as a failure.", "M6U6")]),

Q("c7", "single", "D4", "M1U5", "analyse", also_units=["M1U3"],
  stem="You need to prevent similar regressions in the premium calculation from passing evaluation. What should you do?",
  options=[
      opt("a", "Add tests that exercise the premium calculation to `build-test`, and require review by the owners of `src/Premiums/`.", "Correct. The checks then match the risk of the change, and the right experts review it."),
      opt("b", "Require Copilot cloud agent to state its confidence in the change in each pull request description.", "Incorrect. Evaluation must rest on system signals, not on the agent's confidence."),
      opt("c", "Run `build-test` twice for each pull request, and merge only when both of the runs pass.", "Incorrect. Two runs of checks that do not cover the calculation produce the same blind spot twice."),
      opt("d", "Require two approving reviews, from any developers, for each pull request that an agent opens.", "Incorrect. More approvals by people who do not own the area do not add the missing evidence."),
  ],
  answer=["a"],
  explanation="A passing build does not mean that a change is complete or low risk: checks validate only what they are designed to detect. The post-incident question is whether the checks matched the risk of the change. Here they did not, so the fix adds evidence that covers the risk (tests for the calculation) and routes the change to the owners of the area through CODEOWNERS and required reviews.",
  takeaway="Blind trust in automation: CI passed is not enough. Make the checks match the risk, and route the change to its owners.",
  evidence=[lq("Blind trust in automation: Passing CI matters, but checks only validate what they're designed to detect. A passing build does not automatically mean the change is complete, appropriate, or low risk.", "M1U5"),
            lq("Did the checks match the risk of the change?", "M1U5"),
            lq("Combine checks with CODEOWNERS, required reviews, and risk-based approvals", "M1U5"),
            lq("agent evaluation must be grounded in system signals, not in the agent's confidence.", "M1U3")]),

Q("c8", "dropdown", "D4", "M5U5", "apply", also_units=["M6U6", "M6U7"], docs=["expressions", "store-data"],
  stem="You need to complete the steps in `ci.yml` that produce the test report, to meet the technical requirements. How should you complete the workflow?",
  template="      - name: Run tests\n        run: dotnet test --logger trx --results-directory reports\n\n      - name: Upload test report\n        if: ${{ [[cond]] }}\n"
           "        uses: actions/upload-artifact@v4\n        with:\n          name: test-report\n          path: reports/\n          [[key]]: 30\n",
  blanks={
      "cond": {"options": ["always()", "failure()", "success()"], "answer": "always()",
               "rationale": "`always()` runs the upload whether the tests passed or failed. `success()`, the default, would skip the upload exactly when the report matters most, and `failure()` would skip it for passing runs."},
      "key": {"options": ["overwrite", "retention-days", "timeout-minutes"], "answer": "retention-days",
              "rationale": "`retention-days` sets a custom retention period for this artifact. It cannot exceed the limit of the repository, the organization or the enterprise."},
  },
  explanation="Evaluation evidence must exist for every run, including the failed ones, and it must be retained long enough for audits and incident response. A step after a failing step is skipped unless its condition includes a status function, so the upload uses `always()`. The default retention of 90 days is replaced for this artifact with `retention-days`.",
  takeaway="Evidence for every run: `if: ${{ always() }}` on the upload. Custom lifetime: `retention-days`.",
  evidence=[lq("Use artifacts to store outputs such as test results or reports", "M5U5"),
            lq("By default, GitHub stores workflow logs and artifacts for 90 days, after which they are automatically deleted.", "M5U5"),
            lq("Decision guidance: Artifacts should be directly accessible and retained long enough for audits and incident response.", "M6U6"),
            lq("Missing audit trail | no artifacts, only console logs | can't prove what happened | artifact uploads + evidence-first workflows", "M6U7"),
            dq("Causes the step to always execute, and returns `true`, even when canceled.", "expressions"),
            dq("you can use `retention-days` with the `upload-artifact` action.", "store-data"),
            dq("The `retention-days` value cannot exceed the retention limit set by the repository, organization, or enterprise.", "store-data")]),

Q("c9", "single", "D5", "M4U3", "apply", also_units=["M4U2"],
  stem="You need to resolve the conflicts between the documentation agent and the refactoring agent and meet the related technical requirement. What should you do?",
  options=[
      opt("a", "Run the documentation agent only after the pull request of the refactoring agent is merged.", "Incorrect. That makes the agents sequential, and the requirement says that they must keep working in parallel."),
      opt("b", "Put the workflows of both agents in one concurrency group, so that only one of them runs at a time.", "Incorrect. A shared concurrency group serializes the agents, which also breaks the parallel requirement."),
      opt("c", "Limit the documentation agent to `docs/`, so that the two agents never change the same files.", "Correct. Parallel work is safe when scope boundaries prevent overlap."),
      opt("d", "Add a merge validation check that fails when a pull request conflicts with `main`.", "Incorrect. The check detects the conflicts earlier, but it does not prevent the agents from colliding."),
  ],
  answer=["c"],
  explanation="Parallel orchestration is appropriate only when scope boundaries prevent overlap. If agents can collide on the same files, parallelism increases instability rather than throughput. Giving each agent a separate path, documentation in `docs/` and code in `src/`, keeps both agents running in parallel without conflicts.",
  takeaway="Parallel agents need isolated paths. Overlapping scope + parallelism = instability.",
  evidence=[lq("Parallel orchestration is appropriate when scope boundaries prevent overlap.", "M4U3"),
            lq("The core design requirement for parallel orchestration is isolation: if agents can collide on the same files, parallelism will increase instability rather than throughput.", "M4U3"),
            lq("Use parallel orchestration only when agents operate on isolated paths.", "M4U3")]),

Q("c10", "statements", "D6", "M6U7", "understand",
  stem="You are defining the governance review cadence for `claims-api`.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "Workflow permissions and secret scopes should be reviewed monthly.", "answer": "yes",
       "explanation": "Permissions and secret scopes drift as workflows change, so they are reviewed every month."},
      {"id": "s2", "statement": "The required reviewers of the `production` environment should be audited weekly.", "answer": "no",
       "explanation": "Environment reviewers are part of the quarterly audit, together with rulesets, CODEOWNERS and retention."},
      {"id": "s3", "statement": "Failed runs and common policy violations should be reviewed weekly.", "answer": "yes",
       "explanation": "Failed runs and policy violations are the fastest-moving signals, so they are reviewed every week."},
  ],
  explanation="Governance drift is inevitable, so governance is an operational loop with a cadence. Weekly reviews look at failed runs and common policy violations. Monthly reviews look at workflow permissions and secret scopes. Quarterly audits cover rulesets, CODEOWNERS, environment reviewers, and retention and evidence.",
  takeaway="Weekly: failed runs and violations. Monthly: permissions and secret scopes. Quarterly: rulesets, CODEOWNERS, environment reviewers, retention.",
  evidence=[lq("Weekly: review failed runs and common policy violations", "M6U7"),
            lq("Monthly: review workflow permissions and secret scopes", "M6U7"),
            lq("Quarterly: audit rulesets, CODEOWNERS, environment reviewers, retention/evidence", "M6U7"),
            lq("Governance requires continuous monitoring and improvement.", "M6U7")]),
]

CASE = {"id": "x3-case-fabrikam", "type": "case", "domain": "D1", "title": "Case study: Fabrikam, Inc.", "scenario": SCENARIO, "questions": SUBS}
