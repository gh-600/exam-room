"""Drill 1 (14 December 2026): ten questions on the GitHub Docs pages that the GH-600 study guide lists as
documentation and that exams 1 to 3 did not test: organization custom agents, custom agents in the Copilot SDK,
the implementation planner profile, and the guardrails tutorial for Copilot in the cloud."""
from lib import Q, opt, lq, dq, dn, YESNO, PART

QUESTIONS = [

# ---------------- D1 (1)
Q("dr1-d1-org-agents-statements", "statements", "D1", "M6U7", "understand", also_units=["M6U3"], docs=["org-agents"],
  stem="An organization named Org1 stores its custom agents in the `/agents` directory of a private repository named `.github-private`. Org1 belongs to an enterprise named Ent1.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "A member of Org1 who has no access to `.github-private` can still use the custom agents that are stored there.", "answer": "yes",
       "explanation": "Organization custom agents are available to all members of the organization, regardless of whether they have access to the repository itself."},
      {"id": "s2", "statement": "To let all members of Org1 read and edit the agent profiles directly, Org1 must make `.github-private` public.", "answer": "no",
       "explanation": "For direct collaboration, Docs suggests a `.github` repository with Internal visibility. Public visibility is for open source organizations that want to share their agents."},
      {"id": "s3", "statement": "Enterprise owners of Ent1 can configure a ruleset that restricts custom agents for Org1.", "answer": "yes",
       "explanation": "When an organization is part of an enterprise, enterprise owners can configure a ruleset that restricts custom agents."},
  ],
  explanation="An agent definition is a governed asset, like a workflow. At organization level, profiles live in the `/agents` directory of the organization's `.github` or `.github-private` repository and serve every member, so the repository can stay private. Who can create and change them is a guardrail decision: enterprise owners can restrict custom agents with a ruleset.",
  takeaway="Organization agents: `/agents` in `.github` or `.github-private`; usable by every member even when the repository is private; enterprise rulesets can restrict them.",
  evidence=[lq("both agents and their guardrails evolve over time, so ownership must be clearly defined", "M6U7"),
            dq("are stored in the `/agents` directory of your organization's `.github` or `.github-private` repository.", "org-agents"),
            dq("available to all members of the organization, regardless of whether they have access to the repository itself.", "org-agents"),
            dq("consider using a `.github` repository with", "org-agents"),
            dq("enterprise owners can configure a ruleset that restricts", "org-agents")]),

# ---------------- D2 (2)
Q("dr1-d2-sdk-agent-config", "dropdown", "D2", "M3U4", "apply", docs=["sdk-agents"],
  stem="You build an internal tool with the Copilot SDK. A session must offer two custom agents:\n\n"
       "- `researcher` explores the codebase and must not modify files.\n"
       "- `dangerous-cleanup` deletes dead code and must run only when a user explicitly asks for it.\n\n"
       "The session must start with `researcher` active.\n\n"
       "You need to complete the session configuration. How should you complete the configuration?",
  template="const session = await client.createSession({\n    customAgents: [\n        {\n            name: \"researcher\",\n            description: \"Explores the codebase with read-only tools\",\n            tools: [[tools]],\n            prompt: \"Analyze code and answer questions. Do not modify any files.\",\n        },\n"
           "        {\n            name: \"dangerous-cleanup\",\n            description: \"Deletes unused files and dead code\",\n            tools: [\"bash\", \"edit\", \"view\"],\n            prompt: \"Remove dead code and unused files.\",\n            [[flag]]: false,\n        },\n    ],\n    [[select]]: \"researcher\",\n});\n",
  blanks={
      "tools": {"options": ["[\"grep\", \"glob\", \"view\"]", "[\"view\", \"edit\", \"bash\"]", "null"], "answer": "[\"grep\", \"glob\", \"view\"]",
                "rationale": "`grep`, `glob` and `view` only search and read. `edit` and `bash` can change files, and `null` gives the agent every tool configured on the session."},
      "flag": {"options": ["autoSelect", "enabled", "infer"], "answer": "infer",
               "rationale": "`infer: false` stops the runtime from selecting the agent on its own, so it runs only when a user asks for it. The other names are not properties of a custom agent in the SDK."},
      "select": {"options": ["agent", "defaultAgent", "model"], "answer": "agent",
                 "rationale": "`agent` on the session configuration pre-selects a custom agent by its `name`. `defaultAgent` configures the built-in main agent, and `model` picks a model."},
  },
  explanation="In the Copilot SDK, a custom agent is a configuration object attached to the session: a `name` and a `prompt`, plus optional `tools`, `mcpServers` and `infer`. Least privilege is set per agent with an explicit `tools` list, because an omitted or `null` list inherits every session tool. Note that the SDK uses the runtime's tool names (`grep`, `glob`, `view`, `edit`, `bash`), not the aliases of agent profiles (`read`, `search`, `edit`, `execute`).",
  takeaway="SDK agent: explicit `tools` for least privilege, `infer: false` for explicit-only agents, `agent` on the session to pre-select one.",
  evidence=[lq("Repository scope defines where the agent operates, while custom agent configuration defines what the agent can access and do within that boundary.", "M3U4"),
            dq("When `tools` is `null` or omitted, the agent inherits access to all tools configured on the session.", "sdk-agents"),
            dq("Set `infer: false` to prevent the runtime from auto-selecting an agent", "sdk-agents"),
            dq("Name of the custom agent to pre-select at session creation.", "sdk-agents")]),

Q("dr1-d2-sdk-agent-mcp", "single", "D2", "M3U3", "apply", docs=["sdk-agents"],
  stem="An application built with the Copilot SDK defines three custom agents. Only the agent named `db-analyst` may query the reporting database, through a PostgreSQL MCP server that runs with `npx`. The main agent and the other custom agents must not be able to use the server.\n\n"
       "You need to configure the MCP server. What should you do?",
  options=[
      opt("a", "Define the server in the `mcpServers` property of the `db-analyst` agent.", "Correct. Each custom agent can have its own MCP servers, and the others do not get them."),
      opt("b", "Define the server in the `mcpServers` property of the session.", "Incorrect. Session servers are session tools: the main agent can use them, and so can any custom agent whose `tools` list is omitted."),
      opt("c", "Add the server to the MCP configuration of the repository in the settings of Copilot cloud agent.", "Incorrect. That configuration is for Copilot cloud agent on GitHub, not for an SDK application."),
      opt("d", "Publish the server in the MCP registry of the organization, and select the Registry only policy.", "Incorrect. The registry policy decides which servers can run in IDEs and Copilot CLI. It does not assign a server to one agent."),
  ],
  answer=["a"],
  explanation="Controlling MCP is about who gets which tools, not only about connecting them. In the Copilot SDK, each custom agent can carry its own `mcpServers`, so a sensitive data source reaches only the agent that needs it. A server defined on the session becomes a session tool, available to the main agent and to every custom agent without an explicit `tools` list.",
  takeaway="One agent needs a server → put it in that agent's `mcpServers`, not on the session.",
  evidence=[lq("It is also about controlling how those tools are introduced, configured, and governed.", "M3U3"),
            dq("Each custom agent can have its own MCP (Model Context Protocol) servers, giving it access to specialized data sources", "sdk-agents"),
            dq("MCP server configurations specific to this agent", "sdk-agents"),
            dq("When `tools` is `null` or omitted, the agent inherits access to all tools configured on the session.", "sdk-agents")]),

# ---------------- D4 (1)
Q("dr1-d4-planner-tools", "single", "D4", "M2U4", "analyse", docs=["impl-planner", "custom-agents"],
  stem="A custom agent named `implementation-planner` must save each implementation plan as a Markdown file in the repository, so that the team reviews the plan in a pull request before any code is written. Its agent profile contains `tools: [\"read\", \"search\"]`. In every session, the agent describes the plan in its final message but never creates the file. The agent must not run shell commands.\n\n"
       "You need to fix the agent. What should you do?",
  options=[
      opt("a", "Remove the `tools` property, so that the agent can use every tool that it needs.", "Incorrect. An omitted `tools` list gives the agent all tools, including shell commands."),
      opt("b", "Change the property to `tools: [\"read\", \"search\", \"edit\"]`.", "Correct. `edit` lets the agent write the plan file, and without `execute` it still cannot run commands."),
      opt("c", "Add an instruction to the profile that tells the agent to always save the plan as a file.", "Incorrect. The cause is a missing tool. An instruction cannot give the agent a capability that its tool list removes."),
      opt("d", "Change the property to `tools: [\"read\", \"search\", \"edit\", \"execute\"]`.", "Incorrect. `execute` lets the agent run shell commands, which the requirement excludes."),
  ],
  answer=["b"],
  explanation="The failure is a constraint problem, not a reasoning error: the agent cannot write files, so the fix is in its tool list. Learn's rule that a planning agent should be read-only fits plans that live in a pull request description or an issue comment. When the plan is a file, the agent needs `edit`, which is why the implementation planner in GitHub Docs uses `read`, `search` and `edit`, and still has no `execute`.",
  takeaway="Plan in the PR or issue → `read`, `search`. Plan as a file → add `edit`. Never `execute` for a planner.",
  evidence=[lq("A planning agent should be limited to read-only tools so it cannot modify files during planning.", "M2U4"),
            lq("Planning appears in a PR description, an issue comment, or a Github/pull\\_request\\_template.md artifact.", "M2U4"),
            dq("tools: [\"read\", \"search\", \"edit\"]", "impl-planner"),
            dq("Create markdown files with structured plans that development teams can follow", "impl-planner"),
            dq("Execute a command in the appropriate shell for the operating system.", "custom-agents"),
            dq("If unset, defaults to all tools.", "custom-agents")]),

# ---------------- D5 (3)
Q("dr1-d5-org-agent-location", "single", "D5", "M6U7", "apply", docs=["org-agents", "custom-agents"],
  stem="An organization named Org1 has 40 repositories. The platform team maintains a custom agent named `security-reviewer`. Today the agent profile is copied into `.github/agents/` of each repository, and the copies drift apart after each update.\n\n"
       "You need to make one version of the agent available to all members of Org1 in every repository. The profile must not be visible outside Org1. What should you do?",
  options=[
      opt("a", "Keep the profile only in the repository with the most contributors, and link to it from the other repositories.", "Incorrect. A profile in a repository's `.github/agents/` applies to that repository only."),
      opt("b", "Add the content of the profile to `.github/copilot-instructions.md` in each repository.", "Incorrect. Instructions are not an agent, and the copies would still drift apart."),
      opt("c", "Store the profile in the `/agents` directory of a private `.github-private` repository in Org1.", "Correct. Organization custom agents in that directory are available to every member, even when the repository is private."),
      opt("d", "Store the profile in a public repository, and reference it from an agent file in each repository.", "Incorrect. An agent file does not import another profile, and a public repository exposes the profile."),
  ],
  answer=["c"],
  explanation="Agents have a lifecycle: they are deployed, updated and retired, so each one needs a single owned source. An organization custom agent lives in the `/agents` directory of the organization's `.github` or `.github-private` repository and is available to all members, whether or not they can access that repository. One update then reaches every repository. A repository can still override it with a profile of the same name, because the lowest level wins.",
  takeaway="One agent for the whole organization → `/agents` in the organization's `.github` or `.github-private` repository.",
  evidence=[lq("Agent lifecycle management follows a continuous sequence of deployment, monitoring, updating, and eventual retirement.", "M6U7"),
            dq("are stored in the `/agents` directory of your organization's `.github` or `.github-private` repository.", "org-agents"),
            dq("available to all members of the organization, regardless of whether they have access to the repository itself.", "org-agents"),
            dq("In the case of naming conflicts, the lowest level configuration overrides higher-level configurations.", "custom-agents")]),

Q("dr1-d5-agent-exclusive-tools", "single", "D5", "M4U2", "apply", docs=["sdk-agents"],
  stem="An application built with the Copilot SDK registers a custom tool named `analyze-codebase` that returns very large results. When the main agent calls the tool, its context fills up and its answers degrade. A custom agent named `researcher` lists `analyze-codebase` in its `tools`.\n\n"
       "You need to ensure that the main agent delegates all codebase analysis to `researcher` and that `researcher` keeps access to the tool. What should you do?",
  options=[
      opt("a", "Add `analyze-codebase` to the `excludedTools` of the session.", "Incorrect. A session-level exclusion blocks the tool for everyone, `researcher` included."),
      opt("b", "Set `availableTools` on the session to `[\"analyze-codebase\"]`.", "Incorrect. That allowlist applies to the whole session, so the main agent still sees the tool and loses every other one."),
      opt("c", "Set `infer: false` on the `researcher` agent.", "Incorrect. That stops the runtime from selecting `researcher` on its own, the opposite of the goal."),
      opt("d", "Add `analyze-codebase` to the `excludedTools` of `defaultAgent` on the session.", "Correct. The tool is hidden from the main agent and stays available to sub-agents that list it."),
  ],
  answer=["d"],
  explanation="An orchestrator works when each agent has a clear role. Agent-exclusive tools enforce that role in the Copilot SDK: a tool listed in `defaultAgent.excludedTools` stays registered but is hidden from the main agent, so the main agent has to delegate to a sub-agent that lists the tool. Session-level `availableTools` and `excludedTools` apply to everyone, and a session-level exclusion takes precedence.",
  takeaway="Hide a heavy tool from the main agent only → `defaultAgent.excludedTools`; the sub-agent that lists it keeps it.",
  evidence=[lq("A multi-agent system only works well when each agent has a clear role.", "M4U2"),
            dq("Use the `defaultAgent` property on the session configuration to hide specific tools from the default agent", "sdk-agents"),
            dq("These tools are hidden from the main agent but available to sub-agents", "sdk-agents"),
            dq("the session-level exclusion takes precedence", "sdk-agents")]),

Q("dr1-d5-subagent-statements", "statements", "D5", "M4U7", "understand", also_units=["M4U4"], docs=["sdk-agents", "custom-agents"],
  stem="Your team coordinates several custom agents. Some run as sub-agents in an application built with the Copilot SDK. Others are agent profiles (`.agent.md` files) that Copilot cloud agent uses.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "In the Copilot SDK, a sub-agent runs in an isolated context, with its own prompt and its own tool set.", "answer": "yes",
       "explanation": "The runtime runs the sub-agent in an isolated context, with its own prompt and restricted tool set, and streams lifecycle events back to the parent session."},
      {"id": "s2", "statement": "In the Copilot SDK, a sub-agent inherits the skills that are preloaded into the parent agent.", "answer": "no",
       "explanation": "Skills are opt-in: agents receive no skills by default, and sub-agents do not inherit skills from the parent."},
      {"id": "s3", "statement": "In an agent profile, `disable-model-invocation: true` makes the agent available only when someone selects it manually.", "answer": "yes",
       "explanation": "With `disable-model-invocation: true`, the agent must be manually selected. In profiles, `infer` is retired in favor of this setting; in the SDK, `infer: false` has the same effect."},
  ],
  explanation="Sub-agents are an isolation mechanism: each one runs in its own context, with its own prompt, the tools that its configuration allows, and only the skills that it declares, because skills are not inherited from the parent. Selection is a separate control. A profile with `disable-model-invocation: true` cannot be picked automatically, which also means an orchestrator cannot call it as a sub-agent, a common cause of orchestration failures.",
  takeaway="Sub-agent: isolated context, own tools, no inherited skills. Manual-only agent: `disable-model-invocation: true` in a profile, `infer: false` in the SDK.",
  evidence=[lq("Execution isolation is the practice of separating agent activity so that each agent operates within its own controlled scope.", "M4U4"),
            lq("A `disable-model-invocation: true` agent cannot be called as a subagent, which can cause orchestration failures.", "M4U7"),
            dq("running it in an isolated context while streaming lifecycle events back to the parent session", "sdk-agents"),
            dq("sub-agents do not inherit skills from the parent", "sdk-agents"),
            dq("When `true`, the agent must be manually selected.", "custom-agents"),
            dq("Use `disable-model-invocation` and `user-invocable` instead.", "custom-agents")]),

# ---------------- D6 (3)
Q("dr1-d6-secret-placement", "single", "D6", "M6U5", "apply", docs=["build-guardrails", "agent-secrets"],
  stem="Copilot cloud agent works in a GitHub repository named Repo1. A deployment workflow in Repo1 uses a credential named `PROD_DEPLOY_KEY`. The agent also needs an API token for an MCP server. Security requires that the agent never has access to `PROD_DEPLOY_KEY`, in its sessions or in its setup steps.\n\n"
       "You need to store both credentials. What should you do?",
  options=[
      opt("a", "Store both as Agents secrets, and name the MCP token `COPILOT_MCP_API_TOKEN`.", "Incorrect. Agents secrets without the `COPILOT_MCP_` prefix are exposed to Copilot as environment variables."),
      opt("b", "Store `PROD_DEPLOY_KEY` as an Actions secret, and the MCP token as an Agents secret named `COPILOT_MCP_API_TOKEN`.", "Correct. Copilot cannot access Actions secrets, and the prefixed Agents secret reaches only the MCP server."),
      opt("c", "Store both as Actions secrets, and reference the MCP token as `$COPILOT_MCP_API_TOKEN`.", "Incorrect. Only Agents secrets and variables with the `COPILOT_MCP_` prefix are available to the MCP configuration."),
      opt("d", "Store both as Agents secrets, and add an instruction that forbids the agent to read `PROD_DEPLOY_KEY`.", "Incorrect. An instruction is guidance. The secret would still be in the agent's environment."),
  ],
  answer=["b"],
  explanation="Least privilege applies to credentials as much as to token permissions. GitHub keeps two separate stores: Agents secrets and variables reach Copilot (as environment variables, or only to MCP servers when prefixed `COPILOT_MCP_`), while Actions secrets and variables stay with workflows and are never visible to Copilot in its sessions or setup steps.",
  takeaway="Keep a credential away from Copilot → Actions secret. Give it to an MCP server only → Agents secret with `COPILOT_MCP_`.",
  evidence=[lq("Least privilege is implemented by carefully scoping permissions at the workflow and job level, ensuring agents only have access to what they need for each step.", "M6U5"),
            dq("won't be able to access these in its sessions or environment setup steps.", "build-guardrails"),
            dq("as environment variables, except secrets and variables prefixed with `COPILOT_MCP_`, which are only available to MCP servers.", "agent-secrets"),
            dq("Only Agents secrets and variables with this prefix are available to your MCP configuration.", "agent-secrets")]),

Q("dr1-d6-token-statements", "statements", "D6", "M6U5", "understand", also_units=["M3U5"], docs=["build-guardrails", "agent-secrets"],
  stem="An enterprise named Ent1 prepares to enable Copilot cloud agent. An enterprise policy sets the default permissions of the `GITHUB_TOKEN` to read-only. Developers in Ent1 write `copilot-setup-steps.yml` workflows, and some agent sessions will run in a cloud sandbox.\n\n" + YESNO,
  items=[
      {"id": "s1", "statement": "The read-only default limits the token that Copilot receives for its sessions.", "answer": "no",
       "explanation": "The default permissions policy does not affect the token that Copilot receives for its sessions."},
      {"id": "s2", "statement": "The read-only default applies to the `GITHUB_TOKEN` of the steps in `copilot-setup-steps.yml`, unless the workflow sets its own `permissions`.", "answer": "yes",
       "explanation": "The `GITHUB_TOKEN` is used in the setup steps, and developers can set their own `permissions` in these workflow files."},
      {"id": "s3", "statement": "In a session that runs in a cloud sandbox, Copilot can read the Agents variables of the repository.", "answer": "no",
       "explanation": "In a cloud sandbox, only secrets are available, not variables."},
  ],
  explanation="Copilot cloud agent involves two different credentials. Copilot's own session token is provided by GitHub, so the `GITHUB_TOKEN` defaults do not change it. The `GITHUB_TOKEN` matters in `copilot-setup-steps.yml`, where developers can set `permissions` and should keep them minimal. The execution context also decides what Copilot sees: a cloud sandbox gets Agents secrets but not variables.",
  takeaway="`GITHUB_TOKEN` defaults → setup steps only, not Copilot's session token. Cloud sandbox → secrets yes, variables no.",
  evidence=[lq("Broad tokens amplify incidents and increase the potential impact of mistakes.", "M6U5"),
            dq("This policy does not affect the token that", "build-guardrails"),
            dq("used in environment setup steps defined in `copilot-setup-steps.yml` workflow files.", "build-guardrails"),
            dq("developers will be able to set their own `permissions` in these workflow files", "build-guardrails"),
            dq("For sessions running in cloud sandboxes, only secrets will be available.", "build-guardrails")]),

Q("dr1-d6-default-restrictions", "multiple", "D6", "M6U3", "understand", select=2, docs=["build-guardrails"],
  stem="Your enterprise plans rulesets for the repositories where Copilot cloud agent will work. The security team wants to add rules only where Copilot is not already restricted.\n\n"
       "You need to identify the actions that Copilot is already prevented from performing before any rule is added. Which two actions should you identify? " + PART,
  options=[
      opt("a", "Pushing to the default branch", "Correct. Copilot is already restricted from pushing to a default branch."),
      opt("b", "Signing its commits", "Incorrect. Copilot can sign its commits."),
      opt("c", "Opening a draft pull request", "Incorrect. Opening a draft pull request is how Copilot delivers its work."),
      opt("d", "Merging a pull request", "Correct. Copilot is already restricted from merging pull requests."),
      opt("e", "Pushing to its own `copilot/` branch", "Incorrect. Copilot pushes its commits to the branch that it creates."),
  ],
  answer=["a", "d"],
  explanation="Enforcement controls block agent actions that do not meet policy. Copilot cloud agent starts with built-in restrictions: it cannot push to the default branch or merge pull requests. Beyond those, it is subject to rulesets just like human developers, so additional rules, such as required code scanning results, are added where agents work. Check that existing rules do not block it: it can sign commits but may not satisfy other commit metadata rules.",
  takeaway="Built in: no push to the default branch, no merge. Everything else: rulesets, which apply to Copilot like to any developer.",
  evidence=[lq("These controls ensure that agent actions are validated, reviewed, and blocked when they don't meet defined policies.", "M6U3"),
            dq("is already restricted from actions like pushing to a default branch or merging pull requests.", "build-guardrails"),
            dq("is subject to rulesets just like human developers.", "build-guardrails"),
            dq("sign its commits, but it may not be able to follow other rules that restrict commit metadata.", "build-guardrails")]),
]
