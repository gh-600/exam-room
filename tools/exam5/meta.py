"""Why each exam 5 question may be on the exam, and the hand-written lesson titles and watch-outs.
GUIDE = the question follows a "likely question" of the module's exam guide (guides/GH600-GUIA-EXAMEN-Mn.md), which ranks
topics by the Learn emphasis, the study guide bullets and repetition across modules. It is not knowledge of the real item pool."""

GUIDE = "Likely question %s of the %s exam guide."

WHY = {
"x5-m1-push-main": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("GUIDE", GUIDE % ("1", "M1")), ("DG", "M1 unit 4: enforcement requires the controls to be turned on."),
    ("REP", "M6 unit 3: a control that the platform does not enforce will be bypassed."), ("TRAP", "`permissions: contents: read` looks enough, but it does not limit a PAT.")]),
"x5-m1-no-checks": ("Configure agent to produce inspectable artifacts within standard development tooling", [
    ("GUIDE", GUIDE % ("2", "M1")), ("DG", "M1 unit 4 names **Approve and run workflows** as a built-in guardrail."),
    ("DOCS", "GitHub Docs: workflows wait until a user with write access approves them."), ("TRAP", "\"Push again\" looks like a way to retrigger the checks.")]),
"x5-m1-codeowners": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("GUIDE", GUIDE % ("3", "M1")), ("REP", "CODEOWNERS with required review returns in M2 unit 5 and M6 unit 3."),
    ("TRAP", "Most people expect CODEOWNERS on its own to block the merge.")]),
"x5-m1-trail": ("Implement traceability and accountability for agent actions", [
    ("GUIDE", GUIDE % ("5", "M1")), ("DG", "M1 unit 5 lists planless execution as an anti-pattern."),
    ("REP", "The minimum trail returns in M2 unit 7 and M6 unit 6.")]),
"x5-m1-dependency-pr": ("Identify and mitigate common anti-patterns in agents", [
    ("GUIDE", GUIDE % ("8", "M1")), ("DG", "M1 unit 6 names excessive suspicion and excessive trust."),
    ("TRAP", "\"All checks passed\" is the most tempting wrong reason to approve.")]),
"x5-m2-plan-first": ("Configure agent planning to be distinct from agent execution", [
    ("GUIDE", GUIDE % ("1", "M2")), ("SG", "The bullet asks for planning distinct from execution."),
    ("DG", "M2 unit 4 decision guidance: plan-first for high-risk work."), ("TRAP", "The Agents tab shows a plan, which makes it look like the answer.")]),
"x5-m2-planner-profile": ("Configure agent tool permissions", [
    ("GUIDE", GUIDE % ("2", "M2")), ("DG", "M2 unit 4: a planning agent should be limited to read-only tools."),
    ("CODE", "Agent profiles are YAML frontmatter: natural blanks."), ("DOCS", "GitHub Docs define `tools` and `disable-model-invocation` exactly.")]),
"x5-m2-plan-check": ("Validate agent plans", [
    ("GUIDE", GUIDE % ("3", "M2")), ("SG", "The bullet asks to validate agent plans."),
    ("DG", "M2 unit 3 shows the workflow that turns success criteria into a required check."), ("TRAP", "A PR template looks like enforcement.")]),
"x5-m2-risk-routing": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("GUIDE", GUIDE % ("5", "M2")), ("DG", "M6 unit 2: workflow, infrastructure and security paths are high risk by default."),
    ("REP", "Risk tiers return in M2 unit 7 and M6 unit 4."), ("TRAP", "A bypass looks like a fast path for low-risk work.")]),
"x5-m2-tools-statements": ("Configure agent tool permissions", [
    ("GUIDE", GUIDE % ("9", "M2")), ("DOCS", "GitHub Docs state the three cases of `tools` and that unknown names are ignored."),
    ("TRAP", "Writing another agent's name in `tools` looks like a way to delegate.")]),
"x5-m3-job-permissions": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("GUIDE", GUIDE % ("1", "M3")), ("CODE", "Permissions blocks are YAML."),
    ("REP", "Least privilege per job returns in M6 unit 5."), ("TRAP", "A job-level block replaces the workflow block, so `contents: read` disappears.")]),
"x5-m3-mcp-secret": ("Configure agent tool permissions", [
    ("GUIDE", GUIDE % ("2", "M3")), ("DOCS", "GitHub Docs: only `COPILOT_MCP_` Agents secrets reach the MCP configuration."),
    ("TRAP", "An Actions secret, or an Agents secret without the prefix, looks right.")]),
"x5-m3-registry-statements": ("Configure agent tool permissions", [
    ("GUIDE", GUIDE % ("5", "M3")), ("DG", "M3 unit 3 separates the registry from the allow list."),
    ("DOCS", "GitHub Docs give the scope of each control and of the firewall."), ("TRAP", "Most people expect the registry and the firewall to cover the cloud agent's MCP servers.")]),
"x5-m3-setup-steps": ("Configure an agent's execution environment", [
    ("GUIDE", GUIDE % ("6", "M3")), ("CODE", "The setup file is YAML with an exact path and job name."),
    ("DOCS", "GitHub Docs: the file must be on the default branch and contain a single `copilot-setup-steps` job.")]),
"x5-m3-token-pr": ("Configure an agent to be invoked in a CI workflow", [
    ("GUIDE", GUIDE % ("8", "M3")), ("DG", "M3 unit 5 explains why the `GITHUB_TOKEN` does not start extra runs."),
    ("DOCS", "GitHub Docs give the GitHub App token as the way around the approval."), ("TRAP", "More permissions look like the fix.")]),
"x5-m4-shared-branch": ("Apply isolation strategies for parallel agent execution", [
    ("GUIDE", GUIDE % ("1", "M4")), ("SG", "The bullet asks for isolation for parallel execution."),
    ("DG", "M4 unit 4 lists interleaved commits and ambiguous ownership."), ("TRAP", "A concurrency group cleans the run history but does not separate the agents.")]),
"x5-m4-workflow-run": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("GUIDE", GUIDE % ("2", "M4")), ("CODE", "Workflow triggers are YAML."),
    ("DOCS", "GitHub Docs: the run starts regardless of the conclusion."), ("TRAP", "`success()` and `needs` look right but refer to the same run.")]),
"x5-m4-agent-scope": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("GUIDE", GUIDE % ("3", "M4")), ("DG", "M4 unit 2 gives the scope of each agent."),
    ("REP", "Narrow scopes return in M4 unit 4 and M6 unit 5.")]),
"x5-m4-escalate": ("Apply recovery patterns, including rollback and human-in-the-loop", [
    ("GUIDE", GUIDE % ("6", "M4")), ("DG", "M4 unit 5: stop after two failures with the same signature."),
    ("REP", "Escalation returns in M4 unit 7 and M6 unit 7."), ("TRAP", "`continue-on-error` looks like a way to unblock.")]),
"x5-m4-failure-modes": ("Identify failed, partial, or stalled executions", [
    ("GUIDE", GUIDE % ("7", "M4")), ("SG", "The bullet names failed, partial and stalled executions."),
    ("DG", "M4 unit 7 lists the failure modes."), ("TRAP", "A long wait sounds like flapping.")]),
"x5-m5-memory-rule": ("Manage agent memory", [
    ("GUIDE", GUIDE % ("1", "M5")), ("DOCS", "GitHub Docs: a stored fact is not a rule; use custom instructions."),
    ("REP", "M5 unit 4: validation rules live in repository instructions.")]),
"x5-m5-netsdk": ("Analyze agent failures and determine root cause", [
    ("GUIDE", GUIDE % ("5", "M5")), ("DG", "M5 unit 6 classifies failures and the layer that fixes each."),
    ("TRAP", "Changing the target framework makes the error go away.")]),
"x5-m5-pending-check": ("Configure quality gates by using GitHub features", [
    ("GUIDE", GUIDE % ("7", "M5")), ("DOCS", "GitHub Docs give the table of skipped workflows and jobs."),
    ("TRAP", "A skipped job and a skipped workflow look the same.")]),
"x5-m5-up-to-date": ("Maintain agent state across executions", [
    ("GUIDE", GUIDE % ("11", "M5")), ("DG", "M5 unit 4 names up-to-date branches as automatic enforcement."),
    ("DOCS", "GitHub Docs: a re-run uses the same SHA."), ("TRAP", "Re-running checks looks like testing the latest code.")]),
"x5-m5-sarif": ("Generate evaluation signals by using automated scanning tools", [
    ("GUIDE", GUIDE % ("8", "M5")), ("SG", "The bullet names automated scanning tools."),
    ("CODE", "The upload is a YAML step with exact names.")]),
"x5-m6-split-deploy": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("GUIDE", GUIDE % ("2", "M6")), ("DG", "M6 unit 5: isolate high-risk jobs."),
    ("DOCS", "GitHub Docs: environment secrets reach only jobs that reference the environment."), ("TRAP", "Required reviewers look like the fix.")]),
"x5-m6-self-review": ("Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes", [
    ("GUIDE", GUIDE % ("4", "M6")), ("DOCS", "GitHub Docs name the setting **Prevent self-review**."),
    ("TRAP", "More reviewers look safer, but one approval is enough.")]),
"x5-m6-hooks": ("Block actions that violate defined security, compliance, or Responsible AI policies", [
    ("GUIDE", GUIDE % ("6", "M6")), ("DG", "M6 unit 3 decision guidance: use enforceable hooks for blocking."),
    ("REP", "Hooks appear in M2 unit 7."), ("TRAP", "A hook on your own computer does not reach the cloud agent.")]),
"x5-m6-oidc": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("GUIDE", GUIDE % ("7", "M6")), ("CODE", "The login is YAML with exact input names."),
    ("TRAP", "`creds` and `client-secret` are the familiar long-lived options.")]),
"x5-m6-history": ("Enforce governance with GitHub controls", [
    ("GUIDE", GUIDE % ("8", "M6")), ("DOCS", "GitHub Docs describe each ruleset rule."),
    ("TRAP", "Require linear history sounds like it protects history.")]),
}

SPEC = {
"x5-m1-push-main": ("Enforce \"never push to `main`\" with a ruleset, not with `permissions`", "`permissions` limits only the `GITHUB_TOKEN`; a PAT keeps its access."),
"x5-m1-no-checks": ("Copilot's pull requests wait for **Approve and run workflows**", "Approving the runs is not approving the pull request."),
"x5-m1-codeowners": ("CODEOWNERS blocks only with **Require review from Code Owners**", "More approvals can still come from the wrong people."),
"x5-m1-trail": ("The minimum audit trail starts with a goal and a plan", "Passing checks and approvals do not replace them."),
"x5-m1-dependency-pr": ("Review agent work like any contributor's", "Neither \"CI passed\" nor \"AI wrote it\" decides."),
"x5-m2-plan-first": ("Plan-first when approval must come before the code", "The entry point does not decide when validation happens."),
"x5-m2-planner-profile": ("A read-only, manual-only planner profile", "`infer` is the retired name of `disable-model-invocation` and works the other way round."),
"x5-m2-plan-check": ("Make a plan section mandatory with a required check", "Templates and instructions only orient."),
"x5-m2-risk-routing": ("Route each kind of change to a control that matches its risk", "A bypass is never a control."),
"x5-m2-tools-statements": ("`tools`: omitted = all, `[]` = none, a list = only those", "Delegation needs the `agent` alias."),
"x5-m3-job-permissions": ("Fix a 403 with the exact scope on the exact job", "A job block replaces the workflow block."),
"x5-m3-mcp-secret": ("MCP credentials for the cloud agent: `COPILOT_MCP_` Agents secrets", "Actions secrets never reach the agent."),
"x5-m3-registry-statements": ("What the MCP registry and the firewall do not cover", "Registry only blocks connectors in IDEs and the CLI."),
"x5-m3-setup-steps": ("`copilot-setup-steps.yml`: exact path, exact job name, default branch", "It applies to the cloud agent, not to Copilot CLI."),
"x5-m3-token-pr": ("PRs created with the `GITHUB_TOKEN` do not start CI on their own", "Use a GitHub App token or a PAT."),
"x5-m4-shared-branch": ("One branch and one pull request per agent", "A concurrency group is not isolation."),
"x5-m4-workflow-run": ("Chain workflows with `workflow_run` and check the conclusion", "`types: [completed]` includes failed runs."),
"x5-m4-agent-scope": ("Narrow scopes for dependency, refactoring and security agents", "The refactoring agent never touches manifests, lockfiles or workflows."),
"x5-m4-escalate": ("Two identical failures: stop and escalate", "`continue-on-error` hides the failure."),
"x5-m4-failure-modes": ("Partial, stalled, conflicting, flapping", "A long wait for approval is stalled, not flapping."),
"x5-m5-memory-rule": ("Rules for every session go in custom instructions, not in Copilot Memory", "A stored fact is used only when Copilot judges it valid."),
"x5-m5-netsdk": ("A missing SDK is an environment failure", "Fix the environment, never the requirement or the check."),
"x5-m5-pending-check": ("A skipped workflow leaves a required check *Pending*", "A job skipped by `if` reports success."),
"x5-m5-up-to-date": ("Stale results: require branches to be up to date", "A re-run tests the same commit."),
"x5-m5-sarif": ("Third-party scan results: `upload-sarif` with `security-events: write`", "`upload-artifact` stores a file; it does not create alerts."),
"x5-m6-split-deploy": ("Keep production secrets out of the agent's job", "Reviewers delay the job; they do not remove the secret."),
"x5-m6-self-review": ("**Prevent self-review** separates trigger and approval", "One approval from any reviewer is enough."),
"x5-m6-hooks": ("Block commands in the cloud agent with a `preToolUse` hook", "The hook must be in `.github/hooks/` on the default branch."),
"x5-m6-oidc": ("OIDC to Azure without stored secrets", "`id-token: write` belongs to the job that logs in."),
"x5-m6-history": ("**Block force pushes** and **Restrict deletions**", "Linear history does not stop a force push."),
}
