# GH-600 · Guía de estudio oficial, en resumen

**Fuente:** [Study guide for Exam GH-600: Developing in Agentic AI Systems](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600), revisada el 14 de diciembre de 2026.

Las skills van en inglés y literales, porque el examen es en inglés. Cada grupo de skills tiene al lado la unidad de Learn que lo trata. Las unidades son mi asignación, no algo que diga la guía.

---

## Datos del examen

| Dato | Valor |
|---|---|
| Certificación | GitHub Certified: Agentic AI Developer |
| Nota para aprobar | 700 o más (escala de 1 a 1000) |
| Duración | 120 minutos (dato del examen, no de la guía) |
| Funcionalidades | Sobre todo GA; puede haber preview si se usa mucho |
| Idioma | Si no está en tu idioma, puedes pedir 30 minutos extra |
| Entorno | Se puede probar en el [exam sandbox](https://aka.ms/examdemo) |
| Práctica oficial | No hay practice assessment |

La guía avisa de que los bullets ilustran cómo se evalúa cada skill, y de que "Related topics may be covered in the exam".

---

## Perfil del candidato

> "subject matter expertise in operating, integrating, supervising, and governing AI agents inside production-grade SDLC workflows and development environments, ensuring reliability, safety, and velocity using GitHub as the system of record and control plane."

**Responsabilidades del rol:**

- Operating agent workflows inside the SDLC
- Supervising autonomous behavior with GitHub controls
- Evaluating and tuning agent outputs using scans and artifacts
- Configuring custom agents
- Coordinating multi-agent execution safely

**Experiencia esperada:** el SDLC, workflows y controles de GitHub, calidad de código, seguridad y revisión. También agentes de código: GitHub Copilot, servidores MCP y personalización de agentes (custom instructions, custom agents, tools y Copilot setup steps).

**Con quién trabaja:** arquitectos, platform engineers, DevOps, desarrolladores, product managers e ingenieros de seguridad.

---

## Pesos por dominio

| Dominio | Peso | Preguntas de 52 (aprox.) | Módulos de Learn |
|---|---|---|---|
| D1 · Prepare agent architecture and SDLC processes | 15–20 % | 8–10 | M1, M2 |
| D2 · Implement tool use and environment interaction | 20–25 % | 10–13 | M2 (U7), M3 |
| D3 · Manage memory, state, and execution | 10–15 % | 5–8 | M5 (U2–U4) |
| D4 · Perform evaluation, error analysis, and tuning | 15–20 % | 8–10 | M5 (U5–U6) |
| D5 · Orchestrate multi-agent coordination | 15–20 % | 8–10 | M4 |
| D6 · Implement guardrails and accountability | 10–15 % | 5–8 | M6 |

D2 es el dominio con más peso: MCP, herramientas y contexto de ejecución.

---

## Skills medidas

### D1 · Prepare agent architecture and SDLC processes (15–20 %)

**Integrate agents into the software development lifecycle (SDLC)**: M1 U2, M2 U2, M2 U3

- Identify steps for agents to perform
- Identify and mitigate common anti-patterns in agents
- Define inputs, outputs, and success criteria for agents

**Define boundaries between planning, reasoning, and action**: M2 U4

- Configure agent planning to be distinct from agent execution
- Configure an agent to output a structured plan
- Validate agent plans
- Prevent agent action until the agent checked and approved

**Configure observability and control for autonomous agents**: M1 U4, M1 U5, M2 U5, M2 U6

- Plan and implement the degree of agent autonomy, including guardrails
- Configure agent to produce inspectable artifacts within standard development tooling
- Configure human intervention for autonomous agents without slowing delivery

### D2 · Implement tool use and environment interaction (20–25 %)

**Select and configure agent tools**: M2 U7

- Identify required tools
- Configure agent tools
- Configure agent tool permissions

**Configure MCP servers**: M3 U3, M2 U7

- Add an MCP server as a tool to an agent
- Configure a GitHub remote MCP server
- Configure the MCP registries
- Configure MCP allow lists

**Integrate agents within development environments**: M3 U2, M3 U4

- Evaluate the execution context for an agent
- Configure an agent's scope to a specific repository
- Configure an agent to be invoked in a CI workflow
- Configure an agent to use branch-based scope
- Enable an agent to perform autonomous actions, including creating branches and pull requests
- Configure an agent to handle environment-specific constraints

**Operate agents with safe execution paths and robust error handling**: M3 U4, M3 U5

- Implement error handling
- Implement retries
- Implement rollbacks
- Implement escalation paths
- Implement traceability and accountability for agent actions

### D3 · Manage memory, state, and execution (10–15 %)

**Implement agent memory strategies**: M5 U2

- Choose between short-term, long-term, and external memory
- Scope agent memory to task-relevant information
- Define memory expiration, pruning, and reset rules

**Persist agent state and manage context drift**: M5 U3

- Capture task progress and decisions as durable artifacts
- Resume agent work without repeating steps or diverging from prior decisions
- Detect and correct drift during extended agent execution

**Ensure continuity of agent memory and state across tools and environments**: M5 U4

- Share agent state
- Prevent conflicting context
- Prevent stale context

### D4 · Perform evaluation, error analysis, and tuning (15–20 %)

**Define success criteria and evaluation signals for agent tasks**: M5 U5

- Specify expected outcomes and operational constraints for agent tasks
- Identify qualitative and quantitative evaluation signals to evaluate agents
- Align evaluation criteria with development intent
- Generate evaluation signals by using automated scanning tools

**Analyze agent failures and identify root causes**: M5 U6

- Identify failures by using logs, plans, traces, outputs, and workflow artifacts
- Classify root causes, including reasoning errors, tool misuse, and context or environment issues

**Tune agent behavior based on evaluation results**: M5 U6

- Revise instructions, workflows, or constraints
- Refine memory usage
- Refine tool usage and tool access

### D5 · Orchestrate multi-agent coordination (15–20 %)

**Operate and manage multi-agent workflows**: M4 U2, M4 U3, M4 U4, M4 U5

- Apply an orchestration pattern to coordinate multiple agents
- Configure agent isolation for parallel execution
- Detect and resolve agent conflicts, including overlapping code changes, duplicated effort, and contradictory outputs

**Configure observability for multi-agent behavior by using logs, artifacts, and operational signals**: M4 U6, M4 U8

- Configure multi-agent workflows to produce artifacts suitable for review and audit
- Document key decisions, handoffs, and outcomes across agents
- Perform post-hoc analysis of multi-agent behavior

**Detect and respond to multi-agent failures and degraded behavior**: M4 U7

- Identify failed, partial, or stalled agent executions
- Respond to degraded behavior or coordination across agents
- Implement multi-agent recovery patterns, including rollback and human-in-the-loop

**Manage the lifecycle of agents within multi-agent workflows**: M6 U7 (Learn lo trata poco)

- Add agents to existing multi-agent workflows
- Update, reconfigure, or replace agents without disrupting active workflows
- Retire agents while preserving auditability and workflow continuity

### D6 · Implement guardrails and accountability (10–15 %)

**Define autonomy levels**: M6 U2

- Classify agent actions by operational, security, and compliance risk to right-size human interventions
- Assign autonomy levels to maximize delivery speed while remaining compliant with organizational security and Responsible AI standards

**Implement guardrails and human-in-the-loop workflows**: M6 U3, M6 U4, M6 U5, M6 U6

- Identify the subset of actions that require human judgment
- Block actions that violate defined security, compliance, or Responsible AI policies
- Scope permissions and execution contexts to enforce least-privilege access
- Require explicit authorization or controlled paths for irreversible or compliance-sensitive changes
- Preserve execution velocity by minimizing approvals that do not materially reduce risk

---

## Recursos de estudio

### Formación (Learn)

La guía enlaza solo la parte 1 del learning path (M1–M3). La parte 2 (M4–M6) también está publicada, y cubre D3–D6.

| Parte | Módulo | Enlace |
|---|---|---|
| 1 | M1 · Foundations of agentic AI in GitHub | [foundations-agentic-ai](https://learn.microsoft.com/en-us/training/modules/foundations-agentic-ai/) |
| 1 | M2 · Designing agent architecture and SDLC integration | [design-agent-architecture-integration](https://learn.microsoft.com/en-us/training/modules/design-agent-architecture-integration/) |
| 1 | M3 · Tooling, MCP, and agent execution environments | [agent-tooling-mcp-execution-environments](https://learn.microsoft.com/en-us/training/modules/agent-tooling-mcp-execution-environments/) |
| 2 | M4 · Multi-agent systems and orchestration | [multi-agent-systems-orchestration](https://learn.microsoft.com/en-us/training/modules/multi-agent-systems-orchestration/) |
| 2 | M5 · Memory, state, and evaluation | [memory-state-evaluation](https://learn.microsoft.com/en-us/training/modules/memory-state-evaluation/) |
| 2 | M6 · Governance, guardrails, and operations | [governance-guardrails-operations](https://learn.microsoft.com/en-us/training/modules/governance-guardrails-operations/) |

### Documentación (GitHub Docs)

La guía da un enlace por dominio, pero solo hay cinco páginas distintas: D2 y D5 comparten enlace.

| Dominio | Página | Dónde se practica en el Exam Room |
|---|---|---|
| D1 | [Prepare for custom agents (organización)](https://docs.github.com/copilot/how-tos/administer-copilot/manage-for-organization/prepare-for-custom-agents) | Drill 1 |
| D2 y D5 | [Custom agents en el Copilot SDK](https://docs.github.com/copilot/how-tos/copilot-sdk/use-copilot-sdk/custom-agents) | Drill 1 |
| D3 | [Copilot Memory](https://docs.github.com/copilot/concepts/agents/copilot-memory) | Exámenes 3 y 4 |
| D4 | [Implementation planner](https://docs.github.com/copilot/tutorials/customization-library/custom-agents/implementation-planner) | Drill 1 |
| D6 | [Build guardrails](https://docs.github.com/en/copilot/tutorials/cloud-agent/build-guardrails) y [Risks and mitigations](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations) | Drill 1; riesgos también en los exámenes 3 y 4 |

**Enlace roto en la guía:** el de D6 junta dos URL con `%20` y no abre. Los dos enlaces de la tabla son las páginas a las que apunta.

### Otros enlaces de la guía

- [Cómo obtener la certificación](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-developer/)
- [Renovación](https://learn.microsoft.com/en-us/credentials/certifications/renew-your-microsoft-certification): las certificaciones caducan cada año y se renuevan con una evaluación online gratuita.
- [Puntuación e informes](https://learn.microsoft.com/en-us/credentials/certifications/exam-scoring-reports)
- [Exam sandbox](https://aka.ms/examdemo)
- [Adaptaciones (accommodations)](https://learn.microsoft.com/en-us/credentials/certifications/request-accommodations)
- Comunidad: [GitHub Community Discussions](https://github.community/) y [GitHub Blog](https://github.blog/)

---

## Cómo usar esto

1. Usa la lista de skills como checklist: para cada bullet, ¿sabrías decir qué control de GitHub lo implementa?
2. Repasa la guía del módulo que corresponde a cada grupo (M1 a M6, en este mismo lector).
3. Haz el examen del Exam Room y mira el desglose por dominio. Si un dominio queda por debajo del 70 %, vuelve a su grupo de skills.
