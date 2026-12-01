"""Why each question of full exam 3 may be on the exam: the study-guide bullet it maps to, plus the clues that suggest the topic is examinable.

Clue types (kept honest: none of them is knowledge of the real item pool):
- SG    the study guide names the skill (the bullets illustrate what is assessed)
- TEST  the Learn unit says the pattern is tested in the exam
- DG    the Learn unit flags it as "Decision guidance", "Important", "Tip" or "Key takeaway", or gives it as a numbered procedure
- REP   the idea is repeated in several Learn units or modules
- CODE  the unit shows it as YAML/JSON/CLI, the raw material of code-completion items
- LIVE  a candidate who passed in Aug 2026 reported the topic (one first-hand source)
- DOCS  GitHub Docs define the behaviour precisely, so a right answer is unambiguous
- TRAP  a well-known confusion that makes a good distractor

Exam 3 targets the Learn sections that exams 1 and 2 did not quote.
"""

LIVE = "A candidate who passed the live exam (Aug 2026) reported this topic: "

WHY = {
# ---------------- D1
"x3-d1-agent-behavior": ("Identify steps for agents to perform", [
    ("DG", "M1 unit 2 lists the behaviors that make a system an agent, next to the ones that make it an assistant."),
    ("TRAP", "An assistant that writes good code still returns control to the user. The test is who moves the work forward.")]),
"x3-d1-contributor-model": ("Identify and mitigate common anti-patterns in agents", [
    ("DG", "M1 unit 6 names the two errors, excessive suspicion and excessive trust, and gives the questions for a dependency update with extra configuration changes."),
    ("REP", "Blind trust in automation is also an anti-pattern in M1 unit 5."),
    ("TRAP", "\"All checks passed\" is the most tempting wrong reason to approve.")]),
"x3-d1-review-rubric": ("Configure agent to produce inspectable artifacts within standard development tooling", [
    ("DG", "M1 unit 6 gives the six-question rubric as a practical checklist."),
    ("TRAP", "Evidence and Scope are easy to confuse when checks pass but a file is out of plan.")]),
"x3-d1-audit-trail": ("Implement traceability and accountability for agent actions", [
    ("DG", "M1 unit 5 lists the minimum audit trail as six elements."),
    ("REP", "The same trail returns in the observability sets of M2 unit 7 and M6 unit 6.")]),
"x3-d1-plan-entry": ("Configure agent planning to be distinct from agent execution", [
    ("SG", "The bullet asks for planning distinct from execution."),
    ("DG", "M2 unit 4: the design choice is not where the plan starts but when validation happens. Decision guidance: plan-first for high-risk work."),
    ("TRAP", "The Agents tab generates a plan, which makes it look like the answer.")]),
"x3-d1-plan-review": ("Validate agent plans", [
    ("SG", "The bullet asks to validate plans."),
    ("DG", "M1 unit 3 gives the elements of a reviewable plan in a Tip, and M2 unit 5 gives the template with \"Success criteria (verifiable)\"."),
    ("REP", "Verifiable success criteria recur in M2 unit 3 and M5 unit 5.")]),
"x3-d1-phase-visibility": ("Identify steps for agents to perform", [
    ("DG", "M1 unit 3 closes with \"A high-quality agent system makes every phase visible\" and the three properties."),
    ("TRAP", "Plan and checks look fine, so the missing property hides in the delivery step.")]),
# ---------------- D2
"x3-d2-api-change": ("Enable an agent to perform autonomous actions, including creating branches and pull requests", [
    ("SG", "The bullet names creating branches and pull requests."),
    ("DG", "M3 unit 2 gives the sequence as a numbered list and names the API areas."),
    ("TRAP", "Moving the reference of `main` is a valid API call that skips the review.")]),
"x3-d2-dispatch": ("Configure an agent to be invoked in a CI workflow", [
    ("CODE", "M3 unit 2 and M3 unit 4 show `workflow_dispatch` triggers."),
    ("DOCS", "Docs state that the file must be on the default branch and that `--ref` selects another branch."),
    ("LIVE", LIVE + "code completion items.")]),
"x3-d2-workflow-choice": ("Configure an agent to be invoked in a CI workflow", [
    ("DG", "M3 unit 2 contrasts traditional and agentic workflows and lists what agentic workflows are best suited to."),
    ("TRAP", "Agentic workflows extend CI/CD; they do not replace deployment pipelines.")]),
"x3-d2-session-steering": ("Configure human intervention for autonomous agents without slowing delivery", [
    ("REP", "Session visibility and follow-up prompts appear in M3 unit 2 and M3 unit 5."),
    ("DOCS", "Docs describe steering from the prompt box below the session log."),
    ("LIVE", LIVE + "logs and session history.")]),
"x3-d2-registry-discovery": ("Configure the MCP registries", [
    ("SG", "The bullet names the MCP registries."),
    ("DG", "M3 unit 3 gives the policy steps and the two options as a numbered procedure."),
    ("TRAP", "Registry only also blocks connectors, which the Docs state and the module does not."),
    ("LIVE", LIVE + "MCP tool restriction.")]),
"x3-d2-escalation-job": ("Implement escalation paths", [
    ("SG", "The bullet names escalation paths."),
    ("DG", "M3 unit 5 lists the three ways to implement escalation."),
    ("CODE", "`needs` and `failure()` are the YAML of a completion item."),
    ("LIVE", LIVE + "completing workflow YAML.")]),
"x3-d2-context-statements": ("Evaluate the execution context for an agent", [
    ("SG", "The bullet names the execution context."),
    ("DG", "M3 unit 4 lists what custom agents define and what they do not."),
    ("TRAP", "It is natural to assume that an agent profile decides the branch.")]),
"x3-d2-push-scope": ("Configure an agent to use branch-based scope", [
    ("DG", "M1 unit 4: what the agent can do reduces to what the workflow token and tool credentials can do."),
    ("REP", "Branch isolation recurs in M3 unit 4, M3 unit 5 and M4 unit 4."),
    ("TRAP", "`permissions` looks like a complete answer, but it does not limit a personal access token."),
    ("LIVE", LIVE + "GITHUB_TOKEN scope and permissions blocks.")]),
# ---------------- D3
"x3-d3-memory-statements": ("Define memory expiration, pruning, and reset rules", [
    ("SG", "The bullet names expiration."),
    ("DOCS", "Docs define the scope and the expiry of Copilot Memory precisely."),
    ("LIVE", LIVE + "Copilot Memory.")]),
"x3-d3-maintenance": ("Define memory expiration, pruning, and reset rules", [
    ("SG", "The bullet names expiration, pruning and reset."),
    ("REP", "M5 unit 2 and M5 unit 3 both describe the four maintenance rules.")]),
"x3-d3-delete-memory": ("Prevent stale context", [
    ("DOCS", "Docs: to stop a memory from being used, delete it explicitly; hidden is not deleted."),
    ("TRAP", "Waiting for expiry sounds safe, but an upvote resets the period."),
    ("LIVE", LIVE + "Copilot Memory.")]),
"x3-d3-delegate": ("Share agent state", [
    ("DG", "M5 unit 4 opens with work that starts in an IDE, continues in a CLI and finishes on GitHub."),
    ("DOCS", "Docs: `/delegate` targets the current branch unless `--base` is given."),
    ("TRAP", "Autopilot also works without prompts, but it runs locally.")]),
# ---------------- D4
"x3-d4-log-sdk": ("Classify root causes, including reasoning errors, tool misuse, and context or environment issues", [
    ("SG", "The bullet names environment issues."),
    ("DG", "M5 unit 6 names three areas of improvement: prompts, memory, tool configuration."),
    ("LIVE", LIVE + "reading logs.")]),
"x3-d4-permission-error": ("Identify failures by using logs, plans, traces, outputs, and workflow artifacts", [
    ("DG", "M6 unit 5: elevate permissions only where needed, and treat `pull-requests: write` as elevated."),
    ("TRAP", "`write-all` fixes the error and fails the least-privilege requirement."),
    ("LIVE", LIVE + "permissions blocks and GITHUB_TOKEN scope.")]),
"x3-d4-sarif": ("Generate evaluation signals by using automated scanning tools", [
    ("SG", "The bullet names automated scanning tools."),
    ("REP", "SARIF uploads appear in M1 unit 3; security in evaluation recurs in M5 unit 5."),
    ("CODE", "Action name, input and permission are the parts of a completion item.")]),
"x3-d4-check-mapping": ("Identify qualitative and quantitative evaluation signals to evaluate agents", [
    ("DG", "M6 unit 3 maps required checks to quality, risk and policy."),
    ("REP", "Dependency review and security scans as signals recur in M5 unit 5.")]),
"x3-d4-tuning-traceability": ("Revise instructions, workflows, or constraints", [
    ("SG", "The bullet names the revision of instructions and workflows."),
    ("DG", "M5 unit 6 ends with \"Maintain traceability\" for every improvement.")]),
"x3-d4-eval-flow": ("Align evaluation criteria with development intent", [
    ("DG", "M5 unit 5 gives the end-to-end evaluation flow as a numbered list."),
    ("DOCS", "Docs: the cloud agent cannot approve or merge a pull request.")]),
"x3-d4-self-approval": ("Identify failures by using logs, plans, traces, outputs, and workflow artifacts", [
    ("DOCS", "Docs: the user who asked Copilot to create a pull request cannot approve it."),
    ("TRAP", "The additional approval for unattributed pull requests sounds like the cause.")]),
# ---------------- D5
"x3-d5-scope-boundaries": ("Detect and resolve agent conflicts, including overlapping code changes, duplicated effort, and contradictory outputs", [
    ("DG", "M4 unit 2 defines the scope of each of the three agents."),
    ("REP", "The same three agents recur through module 4.")]),
"x3-d5-hidden-orchestration": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("DG", "M4 unit 3 key takeaway: express orchestration through Actions events and shared artifacts."),
    ("TRAP", "Direct agent-to-agent calls look simpler than artifacts.")]),
"x3-d5-thrash": ("Configure agent isolation for parallel execution", [
    ("SG", "The bullet names isolation for parallel execution."),
    ("DG", "M4 unit 4 explains thrashing and gives the branch naming pattern."),
    ("TRAP", "A concurrency group reduces the noise in the run history but leaves the shared branch.")]),
"x3-d5-rollback-readiness": ("Implement multi-agent recovery patterns, including rollback and human-in-the-loop", [
    ("SG", "The bullet names rollback."),
    ("REP", "Small PRs for rollback recur in M4 unit 7 and M6 unit 7.")]),
"x3-d5-diagnose-evidence": ("Perform post-hoc analysis of multi-agent behavior", [
    ("DG", "M4 unit 7 maps each evidence source to the question it answers.")]),
"x3-d5-escalation-threshold": ("Respond to degraded behavior or coordination across agents", [
    ("DG", "M4 unit 7 gives a concrete threshold: the same required check failing twice."),
    ("REP", "Bounded retries and escalation recur in M3 unit 5 and M6 unit 7.")]),
"x3-d5-failure-statements": ("Identify failed, partial, or stalled agent executions", [
    ("SG", "The bullet names failed, partial and stalled executions."),
    ("DG", "M4 unit 7 lists the four failure modes."),
    ("TRAP", "Stalled and flapping are easy to swap.")]),
"x3-d5-attribution": ("Configure multi-agent workflows to produce artifacts suitable for review and audit", [
    ("DG", "M4 unit 6 gives the title and label conventions."),
    ("CODE", "M4 unit 4 shows the branch naming pattern."),
    ("LIVE", LIVE + "completing workflow YAML.")]),
# ---------------- D6
"x3-d6-drift": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("DG", "M6 unit 3 Decision guidance: renaming or removing required checks is high risk."),
    ("REP", "Governance drift returns in M6 unit 7.")]),
"x3-d6-ruleset-rules": ("Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes", [
    ("DG", "M6 unit 3 lists the baseline rules for `main`."),
    ("DOCS", "Docs define both rules, and both are on by default."),
    ("TRAP", "Require linear history sounds like history protection.")]),
"x3-d6-third-party": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("DG", "M6 unit 5 lists pinning and minimizing third-party actions as additional controls."),
    ("DOCS", "Docs define the selective policy and the SHA pinning requirement.")]),
"x3-d6-layered": ("Block actions that violate defined security, compliance, or Responsible AI policies", [
    ("DG", "M6 unit 3: \"Controls in docs only\" is an anti-pattern, and the layered enforcement model."),
    ("REP", "Guidance versus enforcement recurs in M2 unit 4 and M2 unit 7.")]),
"x3-d6-split-jobs": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("SG", "The bullet names permissions and execution contexts."),
    ("DG", "M6 unit 5: isolate workflows so high-risk jobs don't share permissions with low-risk jobs."),
    ("LIVE", LIVE + "permissions blocks.")]),
"x3-d6-posthoc-statements": ("Implement traceability and accountability for agent actions", [
    ("DOCS", "The Responsible AI application card describes the commit attribution and the link to the session logs."),
    ("LIVE", LIVE + "logs and session history.")]),
# ---------------- case study (Fabrikam)
"c1": ("Implement traceability and accountability for agent actions", [
    ("DG", "M1 unit 5 opens with \"Responsibility does not move with execution\" and lists the accountable parties."),
    ("TRAP", "Commit attribution to Copilot looks like ownership.")]),
"c2": ("Prevent agent action until the agent checked and approved", [
    ("DG", "M2 unit 5: if an agent can bypass required checks, the architecture loses its safety mechanisms."),
    ("TRAP", "Adding more rules does nothing for an actor that bypasses them.")]),
"c3": ("Configure an agent to use branch-based scope", [
    ("CODE", "Checkout `ref` and `permissions` are completion material."),
    ("DOCS", "Docs define `github.head_ref` and the merge ref of `pull_request`."),
    ("LIVE", LIVE + "permissions blocks.")]),
"c4": ("Configure agent tool permissions", [
    ("DG", "M3 unit 5 lists what repository and organization settings control, including the GITHUB_TOKEN."),
    ("DOCS", "Docs describe the setting that lets workflows create and approve pull requests.")]),
"c5": ("Capture task progress and decisions as durable artifacts", [
    ("SG", "The bullet names decisions as durable artifacts."),
    ("REP", "The pull request as state anchor recurs in M5 unit 3 and M5 unit 4.")]),
"c6": ("Define memory expiration, pruning, and reset rules", [
    ("SG", "The bullet names pruning."),
    ("DG", "M5 unit 3 lists the pruning practices.")]),
"c7": ("Align evaluation criteria with development intent", [
    ("DG", "M1 unit 5 asks whether the checks matched the risk of the change."),
    ("TRAP", "Agent confidence looks like an evaluation signal.")]),
"c8": ("Configure agent to produce inspectable artifacts within standard development tooling", [
    ("CODE", "`if: always()` and `retention-days` are completion material."),
    ("REP", "Retention of evidence recurs in M5 unit 3, M5 unit 5 and M6 unit 6.")]),
"c9": ("Configure agent isolation for parallel execution", [
    ("SG", "The bullet names isolation for parallel execution."),
    ("DG", "M4 unit 3 key takeaway: parallel orchestration only on isolated paths.")]),
"c10": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("DG", "M6 unit 7 gives the recommended cadence as a list.")]),
}

LABEL = {"SG": "Study guide", "TEST": "Learn says it is tested", "DG": "Emphasised in Learn", "REP": "Repeated across modules",
         "CODE": "Code in the unit", "LIVE": "Reported from the live exam", "DOCS": "Precise in GitHub Docs", "TRAP": "Classic trap"}


def why(qid, domain):
    skill, clues = WHY[qid]
    strong = any(k in ("TEST", "LIVE") for k, _ in clues) or sum(k in ("DG", "SG", "REP") for k, _ in clues) >= 2
    return {"skill": skill, "strength": "strong" if strong else "moderate",
            "clues": [{"kind": LABEL[k], "text": t} for k, t in clues]}

# ---------------- Drill added on 1 December 2026 (drill.py)
WHY.update({
"x3-d1-job-outputs": ("Configure an agent to be invoked in a CI workflow", [
    ("DG", "M2 unit 6 calls outputs \"workflow contracts\" and gives the step, job and environment variable rules as a list."),
    ("CODE", "The unit shows `$GITHUB_OUTPUT`, `outputs:` and `needs.<job>.outputs` in YAML."),
    ("LIVE", LIVE + "workflow YAML."),
    ("TRAP", "`GITHUB_ENV` looks right but never leaves the job.")]),
"x3-d1-system-of-record": ("Configure agent to produce inspectable artifacts within standard development tooling", [
    ("DG", "M1 unit 4 lists which GitHub artifact holds intent, evidence and decisions."),
    ("REP", "Traceability through GitHub artifacts returns in M1 unit 5 and M6 unit 6.")]),
"x3-d1-control-plane-config": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("DG", "M1 unit 4: GitHub is the control plane only \"when configured by policy\"."),
    ("REP", "M6 unit 3: a control that the platform does not enforce is optional."),
    ("TRAP", "Copying `.github/` copies files, not rulesets.")]),
"x3-d2-mcp-local": ("Configure agent tool permissions", [
    ("LIVE", LIVE + "restricting MCP tools."),
    ("CODE", "The configuration is JSON with three precise rules: `type`, `tools` and `$COPILOT_MCP_` references."),
    ("DOCS", "GitHub Docs state that `tools` is required and that referenced names must start with `COPILOT_MCP_`.")]),
"x3-d2-cli-ci-auth": ("Configure an agent to be invoked in a CI workflow", [
    ("LIVE", LIVE + "permissions blocks and the scope of the `GITHUB_TOKEN`."),
    ("DOCS", "GitHub Docs name the exact permission: `copilot-requests: write`."),
    ("TRAP", "A personal access token works, so it is the tempting answer when the stem excludes long-lived credentials.")]),
"x3-d2-environment-protections": ("Configure an agent to handle environment-specific constraints", [
    ("DG", "M3 unit 5 lists what environments add: approvals, secret access, deployment targets."),
    ("REP", "Environments return in M2 unit 6 and M6 unit 4."),
    ("DOCS", "Each protection setting has one precise effect, which makes clean distractors.")]),
"x3-d2-token-pr-trigger": ("Configure an agent to be invoked in a CI workflow", [
    ("LIVE", LIVE + "the scope of the `GITHUB_TOKEN`."),
    ("DG", "M3 unit 5 contrasts the `GITHUB_TOKEN` with GitHub App tokens and personal access tokens."),
    ("DOCS", "GitHub Docs describe the approval-required state for pull requests created with the `GITHUB_TOKEN`.")]),
"x3-d3-memory-governance": ("Define memory expiration, pruning, and reset rules", [
    ("LIVE", LIVE + "Copilot Memory."),
    ("DOCS", "GitHub Docs say who can delete repository facts, that forks do not copy them, and what owners can do with user preferences.")]),
"x3-d3-resume-session": ("Capture task progress and decisions as durable artifacts", [
    ("DG", "M5 unit 3 lists the outcomes of durable state: no duplicated work, aligned decisions across sessions."),
    ("DOCS", "GitHub Docs give the hard limit of 59 minutes and how to continue on a pull request."),
    ("TRAP", "`timeout-minutes` of the setup job looks like the fix, but it applies to the setup steps and accepts at most 59.")]),
"x3-d4-required-check-events": ("Identify failed, partial, or stalled agent executions", [
    ("REP", "Required checks as merge gates appear in M5 units 3 and 5 and in M6 unit 3."),
    ("DOCS", "GitHub Docs list the events whose checks count for a pull request."),
    ("TRAP", "A green check on the head commit that does not satisfy the rule.")]),
"x3-d4-otel-capture": ("Identify failures by using logs, plans, traces, outputs, and workflow artifacts", [
    ("SG", "The bullet names traces."),
    ("LIVE", LIVE + "logs and session history."),
    ("DOCS", "GitHub Docs state that content is excluded by default and list the capture classes.")]),
"x3-d4-validation-tools": ("Generate evaluation signals by using automated scanning tools", [
    ("SG", "The bullet names automated scanning tools."),
    ("DOCS", "GitHub Docs describe the built-in validation tools and when to disable them."),
    ("TRAP", "Turning a setting off with an instruction.")]),
"x3-d5-stage-artifacts": ("Configure multi-agent workflows to produce artifacts suitable for review and audit", [
    ("SG", "The bullet asks for artifacts suitable for review and audit."),
    ("DG", "M4 unit 2 gives the stage-to-artifact table.")]),
"x3-d5-boundary-model": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("DG", "M4 unit 2 states the boundary: agents propose; humans and policy accept."),
    ("REP", "The same split appears in M1 (contributor model) and M6 (humans at decision points)."),
    ("TRAP", "A lead agent that merges sounds like orchestration.")]),
"x3-d5-agent-precedence": ("Update, reconfigure, or replace agents without disrupting active workflows", [
    ("DOCS", "GitHub Docs give the precedence of custom agent profiles across levels."),
    ("TRAP", "Most people expect the enterprise level to win, as it does for policies.")]),
"x3-d6-hook-events": ("Block actions that violate defined security, compliance, or Responsible AI policies", [
    ("LIVE", LIVE + "hooks."),
    ("DG", "M2 unit 7 lists pre-action, post-action and error hooks."),
    ("DOCS", "The hooks reference names one event for each moment.")]),
"x3-d6-env-statements": ("Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes", [
    ("DG", "M6 unit 4 decision guidance: production approvals must be explicit and owned."),
    ("DOCS", "GitHub Docs: one reviewer is enough, secrets wait for approval, a missing environment is created."),
    ("TRAP", "Most people expect a typo in the environment name to fail the run.")]),
"x3-d6-permissions-risk": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("LIVE", LIVE + "permissions blocks and the scope of the `GITHUB_TOKEN`."),
    ("DG", "M6 unit 5: permissions decide what the agent can do, regardless of intent."),
    ("REP", "Least privilege returns in M3 unit 4 and M2 unit 7.")]),
})
