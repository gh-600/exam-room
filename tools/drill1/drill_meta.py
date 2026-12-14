"""Why each drill question may be on the exam, and the hand-written lesson titles and watch-outs."""

SG_DOC = "The GH-600 study guide lists this GitHub Docs page as documentation for the domain."

WHY = {
"dr1-d1-org-agents-statements": ("Plan and implement the degree of agent autonomy, including guardrails", [
    ("SG", SG_DOC + " (Prepare agent architecture and SDLC processes)"),
    ("DOCS", "GitHub Docs give exact rules: where organization agents live, who can use them, and that enterprise rulesets can restrict them."),
    ("TRAP", "Most people expect a private repository to hide its agents from members who cannot open it.")]),
"dr1-d2-sdk-agent-config": ("Configure agent tool permissions", [
    ("SG", SG_DOC + " (Implement tool use and environment interaction)"),
    ("CODE", "The page is built on code: `customAgents`, `tools`, `infer` and `agent` are natural blanks."),
    ("TRAP", "`infer: false` in the SDK and `disable-model-invocation: true` in a profile do the same thing under different names.")]),
"dr1-d2-sdk-agent-mcp": ("Configure agent tool permissions", [
    ("SG", SG_DOC + " (Implement tool use and environment interaction)"),
    ("REP", "Scoping MCP servers to the agent that needs them repeats the least-privilege idea of M3 unit 3 and M6 unit 5."),
    ("TRAP", "The registry and the cloud agent's repository configuration both sound right, but neither applies to an SDK application.")]),
"dr1-d4-planner-tools": ("Revise instructions, workflows, or constraints", [
    ("SG", SG_DOC + " (Perform evaluation, error analysis, and tuning)"),
    ("DG", "M2 unit 4 says that a planning agent should be limited to read-only tools."),
    ("TRAP", "The Docs planner includes `edit`, which looks like it breaks the read-only rule until you notice that it writes the plan as a file.")]),
"dr1-d5-org-agent-location": ("Update, reconfigure, or replace agents without disrupting active workflows", [
    ("SG", SG_DOC + " (Prepare agent architecture and SDLC processes)"),
    ("DG", "M6 unit 7 describes the agent lifecycle and asks for clear ownership."),
    ("DOCS", "GitHub Docs name the exact location: `/agents` in the organization's `.github` or `.github-private` repository.")]),
"dr1-d5-agent-exclusive-tools": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("SG", SG_DOC + " (Orchestrate multi-agent coordination)"),
    ("DOCS", "GitHub Docs define three tool filters with different scopes and a precedence rule."),
    ("TRAP", "Session-level `excludedTools` looks like the answer but removes the tool from the sub-agent too.")]),
"dr1-d5-subagent-statements": ("Apply an orchestration pattern to coordinate multiple agents", [
    ("SG", SG_DOC + " (Orchestrate multi-agent coordination)"),
    ("REP", "Isolation per agent is the core of M4 unit 4, and `disable-model-invocation` appears in M4 unit 7."),
    ("TRAP", "Skills look like shared configuration, but sub-agents do not inherit them.")]),
"dr1-d6-secret-placement": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("SG", SG_DOC + " (Implement guardrails and accountability)"),
    ("REP", "The split between Agents and Actions secrets also appears in the cloud agent's secrets documentation and in M3."),
    ("TRAP", "An instruction not to read a secret is guidance; the secret is still in the environment.")]),
"dr1-d6-token-statements": ("Scope permissions and execution contexts to enforce least-privilege access", [
    ("SG", SG_DOC + " (Implement guardrails and accountability)"),
    ("DOCS", "GitHub Docs state that the `GITHUB_TOKEN` policy does not affect Copilot's session token."),
    ("TRAP", "Most people expect a read-only default to limit everything that Copilot does.")]),
"dr1-d6-default-restrictions": ("Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes", [
    ("SG", SG_DOC + " (Implement guardrails and accountability)"),
    ("REP", "That Copilot cannot merge or push to the default branch appears across M1, M3 and M6."),
    ("TRAP", "Learn says that Copilot cannot sign commits; Docs says that it can.")]),
}

SPEC = {
"dr1-d1-org-agents-statements": ("Organization custom agents: where they live, who can use them, who can restrict them",
    "A private `.github-private` repository still serves its agents to every member."),
"dr1-d2-sdk-agent-config": ("Custom agents in the Copilot SDK: `tools`, `infer` and `agent`",
    "An omitted or `null` `tools` list inherits every session tool."),
"dr1-d2-sdk-agent-mcp": ("Give an MCP server to one SDK agent with its own `mcpServers`",
    "A server on the session is a session tool, not a private one."),
"dr1-d4-planner-tools": ("A planner that writes its plan as a file needs `edit`, never `execute`",
    "An instruction cannot add a tool that the profile does not grant."),
"dr1-d5-org-agent-location": ("One agent for a whole organization: `/agents` in `.github` or `.github-private`",
    "A repository profile with the same name still overrides it."),
"dr1-d5-agent-exclusive-tools": ("Agent-exclusive tools: `defaultAgent.excludedTools` forces delegation",
    "A session-level exclusion wins and blocks the tool for everyone."),
"dr1-d5-subagent-statements": ("Sub-agents: isolated context, no inherited skills, manual-only selection",
    "In profiles `infer` is retired; use `disable-model-invocation: true`."),
"dr1-d6-secret-placement": ("Keep a credential away from Copilot: Actions secrets versus Agents secrets",
    "Unprefixed Agents secrets become environment variables of the agent."),
"dr1-d6-token-statements": ("`GITHUB_TOKEN` defaults touch the setup steps, not Copilot's session token",
    "A cloud sandbox gets Agents secrets but not variables."),
"dr1-d6-default-restrictions": ("Copilot's built-in limits: no push to the default branch, no merge",
    "Copilot can sign commits; other commit metadata rules may still block it."),
}
