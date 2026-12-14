"""Full exam 4: why each question may be on the exam (study-guide bullet + clues), and the hand-written lesson titles and watch-outs.
Clue types as in ../exam3/why.py: SG, TEST, DG, REP, CODE, LIVE, DOCS, TRAP. None of them is knowledge of the real item pool."""

LIVE = "A candidate who passed the live exam (Aug 2026) reported this topic: "

WHY = {
# ---------------- D1
"x4-d1-github-evidence": ("Identify steps for agents to perform", [
    ("DG", "M1 unit 2 lists the GitHub artifacts that make agent work visible, one line each."),
    ("REP", "The same artifacts return as the audit trail in M1 unit 5 and as evidence in M6 unit 6.")]),
"x4-d1-agent-statements": ("Identify steps for agents to perform", [
    ("DG", "M1 unit 2 contrasts assistants and agents in a table."),
    ("TRAP", "An assistant that produces good code still leaves every step to the user.")]),
"x4-d1-scoped-responsibility": ("Identify steps for agents to perform", [
    ("SG", "The skill group asks to integrate agents into the SDLC."),
    ("DG", "M2 unit 2 maps SDLC stages to agent responsibilities and ends its example where the agent's scope ends."),
    ("TRAP", "Waiting for the merge looks diligent, but acceptance belongs to checks, reviews and policy.")]),
"x4-d1-success-intent": ("Define inputs, outputs, and success criteria for agents", [
    ("SG", "The bullet names success criteria."),
    ("DG", "M2 unit 3 says \"CI passed\" is necessary but not always sufficient, with the transitive dependency example."),
    ("TRAP", "Green checks are the most tempting definition of done.")]),
"x4-d1-blast-radius": ("Identify and mitigate common anti-patterns in agents", [
    ("DG", "M2 unit 2 gives the boundaries as a bulleted design list."),
    ("REP", "Workflow and infrastructure paths are high risk again in M2 unit 6 and M6 unit 2.")]),
"x4-d1-plan-handoff": ("Prevent agent action until the agent checked and approved", [
    ("SG", "The bullet asks to prevent action until the plan is approved."),
    ("DG", "M2 unit 4 lists the four ways to enforce planning boundaries."),
    ("TRAP", "An instruction not to edit reads like a control, but only tool gating enforces it.")]),
"x4-d1-contributor-statements": ("Identify and mitigate common anti-patterns in agents", [
    ("DG", "M1 unit 6 names excessive suspicion and excessive trust as the two failure modes."),
    ("TRAP", "Both \"an AI wrote it, reject\" and \"automation produced it, accept\" are wrong.")]),
"c1": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("CODE", "M2 unit 5 shows a CODEOWNERS file with `/.github/workflows/` and `/infra/` owned by a platform team."),
    ("DOCS", "GitHub Docs state that code owners are requested automatically and that the ruleset option makes their approval required."),
    ("TRAP", "A bypass list sounds like authority but removes the rules for that actor.")]),
"c2": ("Define inputs, outputs, and success criteria for agents", [
    ("DG", "M6 unit 7 states the rule: a task that cannot be defined precisely should not be executed autonomously."),
    ("REP", "Acceptance criteria and constraints are the task contract of M2 unit 3.")]),
# ---------------- D2
"x4-d2-ide-mcp-series": ("Configure the MCP registries", [
    ("SG", "The skill group names registries and allow lists."),
    ("DOCS", "GitHub Docs define Allow all and Registry only and the surfaces where the policy applies."),
    ("LIVE", LIVE + "MCP configuration."),
    ("TRAP", "Registry only does not apply to Copilot cloud agent.")]),
"x4-d2-agent-profile-mcp": ("Add an MCP server as a tool to an agent", [
    ("SG", "The bullet asks to add an MCP server as a tool to an agent."),
    ("CODE", "The agent profile is YAML with `mcp-servers` and `tools`: natural drop-down blanks."),
    ("LIVE", LIVE + "code completion items.")]),
"x4-d2-cli-deny-precedence": ("Configure agent tool permissions", [
    ("SG", "The bullet names tool permissions."),
    ("DOCS", "The Copilot CLI reference states the precedence rule explicitly."),
    ("TRAP", "`--allow-all` looks like it overrides everything.")]),
"x4-d2-rollback": ("Implement rollbacks", [
    ("SG", "The bullet names rollbacks."),
    ("DG", "M3 unit 5 lists closing the pull request and reverting commits as the two rollback paths."),
    ("TRAP", "A force push to `main` undoes the change but bypasses review.")]),
"x4-d2-context-statements": ("Evaluate the execution context for an agent", [
    ("SG", "The bullet names the execution context."),
    ("DG", "M3 unit 4 separates repository scope from custom agent configuration in one sentence.")]),
"x4-d2-mcp-expansion": ("Configure MCP allow lists", [
    ("DG", "M2 unit 7 says to review MCP expansion like a high-risk dependency."),
    ("DOCS", "GitHub Docs recommend allowlisting specific read-only tools."),
    ("TRAP", "`tools: [\"*\"]` is the default in examples and the wrong answer here.")]),
"x4-d2-test-agent-tools": ("Identify required tools", [
    ("SG", "The bullets name required tools and tool configuration."),
    ("DOCS", "The custom agents reference defines each tool alias and says that an unset list means all tools."),
    ("TRAP", "Omitting `tools` feels like a neutral default but grants everything.")]),
"x4-d2-branch-scope": ("Configure an agent to use branch-based scope", [
    ("SG", "The bullet names branch-based scope."),
    ("DOCS", "GitHub Docs say that `@copilot` on a pull request pushes to that pull request's branch."),
    ("TRAP", "Assigning the issue again starts a new task on a new branch instead of changing the existing pull request.")]),
"c3": ("Enable an agent to perform autonomous actions, including creating branches and pull requests", [
    ("SG", "The bullet names creating pull requests."),
    ("DOCS", "GitHub Docs describe the approval-required state and name the GitHub App token as the alternative."),
    ("TRAP", "More permissions on the token look like the fix, but the token type decides.")]),
"c4": ("Configure a GitHub remote MCP server", [
    ("SG", "The bullet names the GitHub remote MCP server."),
    ("CODE", "GitHub Docs give the JSON with the `/readonly` URL and the `X-MCP-Toolsets` header."),
    ("TRAP", "`GITHUB_TOKEN` is the familiar name, but the cloud agent reads `COPILOT_MCP_`-prefixed secrets.")]),
# ---------------- D3
"x4-d3-store-where": ("Scope agent memory to task-relevant information", [
    ("SG", "The bullet asks to scope memory to task-relevant information."),
    ("DG", "M5 unit 2 states where requirements, processes and noise belong.")]),
"x4-d3-run-state": ("Capture task progress and decisions as durable artifacts", [
    ("DG", "M5 unit 3 lists workflow runs as the place for validation results."),
    ("TRAP", "The first run of the pull request shows where the work started, not where it is now.")]),
"x4-d3-durable-refs": ("Share agent state", [
    ("SG", "The bullet names sharing agent state."),
    ("DG", "M5 unit 4 lists the durable references to share.")]),
"x4-d3-reanchor": ("Prevent stale context", [
    ("SG", "The bullet names stale context."),
    ("DG", "M5 unit 4: always re-anchor to GitHub state when switching environments.")]),
"x4-d3-memory-validation": ("Choose between short-term, long-term, and external memory", [
    ("SG", "The study guide lists the Copilot Memory page as the documentation for this domain."),
    ("DOCS", "GitHub Docs describe citation checks, votes and deletion precisely."),
    ("TRAP", "A stored fact looks like a rule, but only custom instructions are applied consistently.")]),
"x4-d3-decision-anchor": ("Resume agent work without repeating steps or diverging from prior decisions", [
    ("SG", "The bullet names resuming without diverging from prior decisions."),
    ("REP", "Decisions in the pull request appear in M5 units 2, 3 and 4.")]),
"c5": ("Define memory expiration, pruning, and reset rules", [
    ("SG", "The bullet names reset rules."),
    ("DG", "M5 unit 3 lists when to reset and how."),
    ("DOCS", "GitHub Docs give the expiry period and say to delete an unwanted memory explicitly."),
    ("TRAP", "Waiting for expiry looks harmless, but the fact stays usable for weeks.")]),
# ---------------- D4
"x4-d4-root-cause-match": ("Classify root causes, including reasoning errors, tool misuse, and context or environment issues", [
    ("SG", "The bullet names the three root cause categories."),
    ("DG", "M5 unit 6 defines each category in one sentence with examples.")]),
"x4-d4-path-instructions": ("Revise instructions, workflows, or constraints", [
    ("SG", "The bullet names revising instructions."),
    ("CODE", "The file path, extension and `applyTo` key are natural drop-down blanks."),
    ("DOCS", "GitHub Docs define the location, the file name and the frontmatter.")]),
"x4-d4-quality-gate-sequence": ("Align evaluation criteria with development intent", [
    ("DG", "M5 unit 5 gives each step of the gate as a practice list."),
    ("TRAP", "Self-reported confidence looks like a signal but enforces nothing.")]),
"x4-d4-merge-protection": ("Generate evaluation signals by using automated scanning tools", [
    ("SG", "The bullet names automated scanning tools."),
    ("DOCS", "GitHub Docs list the thresholds of the Require code scanning results rule."),
    ("TRAP", "**All** blocks too much; reviewer reminders block nothing.")]),
"x4-d4-plan-vs-commits": ("Identify failures by using logs, plans, traces, outputs, and workflow artifacts", [
    ("SG", "The bullet names plans, logs and artifacts."),
    ("DG", "M5 unit 6 lists the artifacts to inspect when a failure is suspected.")]),
"x4-d4-tool-access": ("Refine tool usage and tool access", [
    ("SG", "The bullet names refining tool access."),
    ("DOCS", "The custom agents reference defines `edit` and `execute`."),
    ("TRAP", "Removing `execute` stops the workaround but also stops the build.")]),
"x4-d4-criteria-location": ("Specify expected outcomes and operational constraints for agent tasks", [
    ("DG", "M5 unit 5 states that success criteria belong in the issue or pull request."),
    ("REP", "M2 unit 3 makes the same point about task contracts.")]),
"c6": ("Generate evaluation signals by using automated scanning tools", [
    ("SG", "The bullet names automated scanning tools."),
    ("CODE", "The workflow has three natural blanks: the permission, the action and its input."),
    ("LIVE", LIVE + "workflow YAML.")]),
"c7": ("Identify failures by using logs, plans, traces, outputs, and workflow artifacts", [
    ("DG", "M4 unit 6 gives the audit log search as a procedure."),
    ("TRAP", "A re-run produces new evidence and hides the question of the old one.")]),
# ---------------- D5
"x4-d5-exercise-roles": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("DG", "The M4 exercise defines the four roles one line each."),
    ("TRAP", "A Reviewer sounds natural but is not one of the exercise's agents.")]),
"x4-d5-handoff-summary": ("Document key decisions, handoffs, and outcomes across agents", [
    ("SG", "The bullet names handoffs and outcomes."),
    ("DG", "The M4 exercise ends with the Orchestrator's handoff summary."),
    ("REP", "M4 unit 6 asks every meaningful step to leave a durable trace.")]),
"x4-d5-semantic-conflict": ("Detect and resolve agent conflicts, including overlapping code changes, duplicated effort, and contradictory outputs", [
    ("SG", "The bullet names overlapping changes and contradictory outputs."),
    ("DG", "M4 unit 5 defines semantic conflicts and the merge validation check."),
    ("TRAP", "Both pull requests pass on their own, so per-PR controls look sufficient.")]),
"x4-d5-escalation-report": ("Implement multi-agent recovery patterns, including rollback and human-in-the-loop", [
    ("DG", "M4 unit 5 lists the three items of the escalation report."),
    ("TRAP", "A confidence score and a full transcript sound helpful but are not in the report.")]),
"x4-d5-duplicate-effort": ("Detect and resolve agent conflicts, including overlapping code changes, duplicated effort, and contradictory outputs", [
    ("SG", "The bullet names duplicated effort."),
    ("DG", "M4 unit 5 warns that without arbitration the first merge wins.")]),
"x4-d5-failure-modes": ("Identify failed, partial, or stalled agent executions", [
    ("SG", "The bullet names failed, partial and stalled executions."),
    ("DG", "M4 unit 7 defines the four failure modes in one list.")]),
"x4-d5-dedicated-workflow": ("Configure agent isolation for parallel execution", [
    ("SG", "The bullet names isolation."),
    ("DG", "M4 unit 4 recommends a dedicated workflow or job per agent.")]),
"c8": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("DG", "M4 unit 3 shows the `workflow_run` pattern as sequential orchestration."),
    ("CODE", "The YAML has three natural blanks."),
    ("DOCS", "GitHub Docs say that the run starts whatever the conclusion, so the `if` is required."),
    ("LIVE", LIVE + "workflow YAML.")]),
"c9": ("Configure agent isolation for parallel execution", [
    ("DG", "M4 unit 2 defines what each agent may change."),
    ("REP", "M4 unit 3 makes isolation the condition for parallel orchestration."),
    ("TRAP", "A shared concurrency group removes the conflict and the parallelism with it.")]),
# ---------------- D6
"x4-d6-evidence-gate": ("Block actions that violate defined security, compliance, or Responsible AI policies", [
    ("DG", "M6 unit 6: treat missing evidence as a failure."),
    ("TRAP", "A template checkbox looks like enforcement.")]),
"x4-d6-observability-statements": ("Implement traceability and accountability for agent actions", [
    ("DG", "M6 unit 6 lists the evidence set and the retention guidance as decision guidance.")]),
"x4-d6-autonomy-match": ("Assign autonomy levels to maximize delivery speed while remaining compliant with organizational security and Responsible AI standards", [
    ("SG", "The bullet names autonomy levels."),
    ("DG", "M6 unit 2 defines the four levels one line each.")]),
"x4-d6-stale-approval": ("Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes", [
    ("DOCS", "GitHub Docs describe how stale approvals are dismissed."),
    ("TRAP", "Code owner review sounds stricter but keeps the earlier approval.")]),
"x4-d6-velocity": ("Preserve execution velocity by minimizing approvals that do not materially reduce risk", [
    ("SG", "The bullet names minimizing approvals."),
    ("DG", "M6 unit 4 separates low-risk actions from medium and high-risk ones.")]),
"c10": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("SG", "The bullet names least-privilege access."),
    ("DOCS", "GitHub Docs state that environment secrets wait for the required reviewers."),
    ("TRAP", "Token permissions look related but do not control secrets.")]),
}

SPEC = {
# ---------------- D1
"x4-d1-github-evidence": ("An agent enters the workflow as a participant: branches, pull requests, checks and reviews record its work",
    "Do not mix up the pull request (what is proposed and why) with the checks (what evidence exists)."),
"x4-d1-agent-statements": ("An assistant suggests and the user applies; an agent plans, uses tools, opens a pull request and iterates",
    "Code quality does not decide the category: who moves the work forward does."),
"x4-d1-scoped-responsibility": ("An implementation-scoped agent is done when its pull request, with plan and expected signals, is open",
    "Waiting for the merge or deploying is outside the agent's scope."),
"x4-d1-success-intent": ("\"CI passed\" is necessary but not sufficient: write the success criterion as the intent of the task",
    "A dependency can be updated while the vulnerable version stays reachable through a transitive dependency."),
"x4-d1-blast-radius": ("Architectural boundaries: limit paths by policy and ownership, work through pull requests, treat workflows and infra as high risk",
    "Reviewing workflow changes like application code is the trap."),
"x4-d1-plan-handoff": ("Planning ends in an approval and an explicit handoff; until then, no tool that writes or executes",
    "\"Do not edit\" in the instructions is guidance, not enforcement."),
"x4-d1-contributor-statements": ("The contributor model: review agent work by the standards of the workflow, not the novelty of the author",
    "Excessive suspicion and excessive trust are both failures."),
"c1": ("Sensitive paths need a CODEOWNERS entry and a ruleset that requires code owner review",
    "CODEOWNERS alone only requests the review; the ruleset makes it required."),
"c2": ("A task that cannot be defined precisely should not be executed autonomously",
    "Letting the agent choose its own criteria means it defines its own success."),
# ---------------- D2
"x4-d2-ide-mcp-series": ("MCP registry: Allow all for discovery, Registry only for enforcement in the IDE and Copilot CLI",
    "The registry policy does not govern Copilot cloud agent, which is configured per repository."),
"x4-d2-agent-profile-mcp": ("A custom agent declares MCP servers in `mcp-servers` and allows tools as `server/tool`",
    "Secrets in a profile use the `COPILOT_MCP_` prefix."),
"x4-d2-cli-deny-precedence": ("In Copilot CLI, deny rules always win, even with `--allow-all`",
    "`--allow-all` does not override an explicit deny."),
"x4-d2-rollback": ("Roll back an agent change: close the pull request if unmerged, revert it if merged",
    "Revert opens a new pull request; it never rewrites history on `main`."),
"x4-d2-context-statements": ("The execution context sets where the agent works; the custom agent sets what it can do there",
    "A custom agent profile does not choose the branch."),
"x4-d2-mcp-expansion": ("New MCP servers: allowlist only the tools needed and review the change like a high-risk dependency",
    "`tools: [\"*\"]` in examples is not a recommendation."),
"x4-d2-test-agent-tools": ("Derive an agent's tool list from its task, and never leave `tools` unset",
    "An unset `tools` property means every tool."),
"x4-d2-branch-scope": ("Branch scope is set by the execution context: a new task gets a new branch, `@copilot` on a PR uses its branch",
    "Copilot also responds on pull requests that people created."),
"c3": ("A pull request opened with the `GITHUB_TOKEN` gets runs that wait for approval; use a GitHub App token",
    "Extra permissions on the `GITHUB_TOKEN` do not change this."),
"c4": ("Remote GitHub MCP for the cloud agent: `/mcp/readonly`, `X-MCP-Toolsets` and a PAT in `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`",
    "The default GitHub MCP server can read only the current repository."),
# ---------------- D3
"x4-d3-store-where": ("Store goals and decisions in issues or PRs, repeatable processes in instructions or skills, and noise nowhere",
    "Storing everything is as wrong as storing nothing."),
"x4-d3-run-state": ("The validation state of a pull request is the latest run on its head commit",
    "The first run of the pull request shows where the work started, not where it is now."),
"x4-d3-durable-refs": ("Share agent state as durable references: PR numbers, branches, SHAs and run links",
    "Pasting copies of context creates a second, drifting truth."),
"x4-d3-reanchor": ("When switching tools or environments, re-anchor to the pull request before acting",
    "Session memory from another tool is not GitHub state."),
"x4-d3-memory-validation": ("Copilot Memory checks citations and votes on facts; rules that must always apply go in custom instructions",
    "A stored memory is not a rule that is always followed."),
"x4-d3-decision-anchor": ("When a decision changes, update the pull request description so the next session starts from it",
    "A decision left only in chat is lost to the next tool."),
"c5": ("Reset rules: rewrite the PR description for a new direction and delete outdated memories explicitly",
    "Expiry is slow and resets when Copilot upvotes the memory."),
# ---------------- D4
"x4-d4-root-cause-match": ("Root causes: reasoning error (wrong decision), tool misuse (wrong workflow or command), context issue (stale information)",
    "A workflow that never ran is tool misuse, not a reasoning error."),
"x4-d4-path-instructions": ("A rule for one folder goes in `.github/instructions/NAME.instructions.md` with `applyTo`",
    "`.github/agents/` is for agent profiles, not instructions."),
"x4-d4-quality-gate-sequence": ("Quality gate: criteria in the issue, workflow on pull requests, required check, review before merge",
    "Self-reported confidence enforces nothing."),
"x4-d4-merge-protection": ("Require code scanning results turns alerts into a merge gate, with thresholds per severity",
    "The Security alerts threshold and the Alerts threshold are separate settings."),
"x4-d4-plan-vs-commits": ("Find a skipped step by comparing the plan with the commits and the workflow logs",
    "A re-run of the same commit repeats the same evidence."),
"x4-d4-tool-access": ("An agent that edits files through the shell is missing the `edit` tool",
    "Removing `execute` blocks the build too."),
"x4-d4-criteria-location": ("Success criteria belong in the issue or pull request, where agent and reviewer both read them",
    "Criteria outside GitHub drift from what the checks test."),
"c6": ("Third-party SARIF reaches code scanning through `upload-sarif`, `sarif_file` and `security-events: write`",
    "`upload-artifact` stores the file but creates no alerts."),
"c7": ("A missing workflow artifact is traced in the organization audit log with `action:artifact.destroy`",
    "Run logs end with the run; they cannot record a later deletion."),
# ---------------- D5
"x4-d5-exercise-roles": ("The Copilot CLI exercise: an Orchestrator coordinates a Planner, a Designer and a Coder",
    "The Orchestrator delegates; it does not write the dashboard itself."),
"x4-d5-handoff-summary": ("A multi-agent run ends with a committed handoff summary of who did what and how it was validated",
    "A terminal session is not a durable record."),
"x4-d5-semantic-conflict": ("Semantic conflicts merge cleanly and break together; a required check on the merged result catches them",
    "CODEOWNERS and labels do not test combined behavior."),
"x4-d5-escalation-report": ("An escalation report says what conflicted, what was attempted and which options exist",
    "Confidence scores and full transcripts are not part of it."),
"x4-d5-duplicate-effort": ("Two fixes for one problem are resolved by the owners, and the decision is recorded",
    "First-to-merge rewards timing, not correctness."),
"x4-d5-failure-modes": ("Multi-agent failure modes: partial execution, stalled workflow, conflicting outputs, flapping",
    "Flapping means reruns that never converge, not repeated identical failures."),
"x4-d5-dedicated-workflow": ("Isolate agents with a dedicated workflow or job each, with its own permissions",
    "A concurrency group serializes runs but leaves shared permissions."),
"c8": ("Run a workflow after another with `workflow_run`, `completed`, and a check on `conclusion`",
    "`workflow_run` starts even when the first workflow fails."),
"c9": ("Parallel agents need scopes that do not overlap, such as manifests for one and `src/` for the other",
    "One general-purpose agent is the anti-pattern, not the fix."),
# ---------------- D6
"x4-d6-evidence-gate": ("Missing evidence is a failure: a required check blocks pull requests without the execution report",
    "Retention keeps evidence that exists; it does not create it."),
"x4-d6-observability-statements": ("Evidence includes the environment approval record and machine-readable files, retained for audits",
    "Deleting artifacts after the merge removes the audit trail."),
"x4-d6-autonomy-match": ("Autonomy levels: read-only, propose-only, execute with guardrails, human-authorized execution",
    "Staging deploys can run with guardrails; production and secrets need a human first."),
"x4-d6-stale-approval": ("Dismiss stale approvals so that commits pushed after an approval need a new review",
    "Code owner review does not dismiss an earlier approval."),
"x4-d6-velocity": ("Automate reading, searching and routine checks; keep approvals for production, workflows and secrets",
    "Approving everything trains reviewers to stop reading."),
"c10": ("Restrict a secret to one job with an environment secret and required reviewers",
    "`permissions` controls the `GITHUB_TOKEN`, not secrets."),
}
