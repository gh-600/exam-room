# GH-600 · Guía de examen · M3 · Tooling, MCP, and Agent Execution Environments

**Dominio:** D2 · Tool use and environment interaction · 20–25 % → **10–13 preguntas** de 52. Es el dominio más pesado y el que más coincide con lo que contó el único testimonio.
**Unidades:** U2 APIs y workflows · U3 MCP, registros y listas blancas · U4 Contexto de ejecución y límites · U5 Límites de ejecución y protecciones.

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

Que configures **lo que el agente puede tocar y con qué credenciales**: herramientas, servidores MCP, tokens, secretos, ramas, repositorios y entorno de ejecución. Es el módulo con más YAML y JSON; espera *drop-downs* de código.

Viñetas del study guide (19, el dominio más ancho): herramientas necesarias · configurar herramientas y sus permisos · añadir un servidor MCP · servidor MCP remoto de GitHub · registros MCP · listas blancas MCP · alcance a un repositorio · alcance por rama · invocar al agente en CI · acciones autónomas (ramas, PR) · restricciones del entorno · contexto de ejecución · errores, reintentos, rollback, escalado · trazabilidad · intervención humana.

---

## 2. Reglas clave para el examen

Las reglas que más deciden respuestas en este módulo. Su código aparece en la columna *Reglas* de los temas más probables y en el [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

- **M3-R1 · `permissions`: lo no declarado pasa a `none`.** Lectura por defecto en el workflow y escritura solo en el job que escribe. Un bloque en el job sustituye al del workflow, así que repite `contents: read` si haces checkout.
- **M3-R2 · `permissions` no toca otros tokens.** Un PAT o un token de App mantiene sus permisos. Para "el agente nunca hace push a main", la respuesta es un ruleset sin bypass.
- **M3-R3 · El `GITHUB_TOKEN` no dispara workflows.** Excepto `workflow_dispatch` y `repository_dispatch`. Un PR creado o actualizado con él genera runs *approval-required*; para checks automáticos, ábrelo con un token de GitHub App.
- **M3-R4 · MCP en el cloud agent.** JSON `mcpServers` en la configuración del repositorio, `tools` obligatorio (`["*"]` = todas). Secretos con prefijo `COPILOT_MCP_` en los secretos de **Agents**, no en los de Actions.
- **M3-R5 · Registro frente a lista blanca.** El registro es un catálogo; **Allow all** no bloquea y **Registry only** sí. Aplica a IDE y Copilot CLI, **no** al cloud agent.
- **M3-R6 · Servidor MCP de GitHub.** Por defecto: solo lectura y solo el repositorio actual. Más alcance: `/mcp/readonly`, `X-MCP-Toolsets` y un PAT en `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`.
- **M3-R7 · El contexto de ejecución lo fija quien ejecuta.** Cloud agent o workflow fijan repositorio, rama y permisos; el custom agent, herramientas e instrucciones. El cloud agent solo empuja a su rama `copilot/…` y no aprueba ni fusiona. Durante la sesión se redirige con un prompt; después, `@copilot` en el PR.
- **M3-R8 · Entorno del cloud agent.** `.github/workflows/copilot-setup-steps.yml`, un único job `copilot-setup-steps`, en la rama por defecto.
- **M3-R9 · Copilot CLI en CI.** Deny prevalece sobre allow, incluso con `--allow-all`. Con el `GITHUB_TOKEN` hace falta `copilot-requests: write`.
- **M3-R10 · Fallar rápido y acotar.** Nada de `continue-on-error: true` en el agente. Reintentos acotados que acaban en fallo, escalado con `needs` + `if: ${{ failure() }}`, rollback = revertir el PR.
- **M3-R11 · El firewall filtra Bash, no MCP.** El firewall del cloud agent no se aplica a los servidores MCP configurados.
- **M3-R12 · Rama + PR, nunca mover `main`.** Por API: leer la ref base → crear la rama → commit → PR.

---

## 3. Temas más probables

| Prob. | Tema | Regla para responder | Reglas |
|---|---|---|---|
| ★★★ | `permissions` del `GITHUB_TOKEN` (testimonio) | Por defecto de solo lectura y elevación por job. Si declaras un permiso, los demás pasan a `none`. Un bloque en el job sustituye al del workflow | M3-R1, M3-R2 |
| ★★★ | El `GITHUB_TOKEN` no dispara workflows | Los eventos que genera no crean runs nuevos, salvo `workflow_dispatch` y `repository_dispatch`. **Cambio reciente en GitHub.com:** si un workflow crea o actualiza un PR con el `GITHUB_TOKEN`, el evento `pull_request` crea runs en estado *approval-required*, y alguien con escritura los arranca con **Approve workflows to run**. Para checks automáticos: token de GitHub App | M3-R3 |
| ★★★ | Servidor MCP en el cloud agent (testimonio) | JSON `mcpServers` en la configuración MCP del repositorio. `tools` es **obligatorio**: lista blanca de herramientas, `["*"]` = todas. `type`: `local`, `stdio`, `http` o `sse` | M3-R4 |
| ★★★ | Secretos para MCP | Se guardan en el entorno de Copilot (secretos de **Agents**) con prefijo `COPILOT_MCP_` y se referencian como `$COPILOT_MCP_X` en `env` (local) o `headers` (remoto). Los secretos de Actions, Codespaces o Dependabot no llegan al agente | M3-R4 |
| ★★★ | Restricción MCP (testimonio) | Registro = catálogo descubrible; lista blanca = lo permitido. Política *MCP Registry URL* + **Allow all** (no bloquea) o **Registry only** (solo servidores del registro; bloquea los *connectors* de Copilot). Aplica a IDE y Copilot CLI, **no al cloud agent** | M3-R5 |
| ★★★ | Entorno del cloud agent | `.github/workflows/copilot-setup-steps.yml`, un único job llamado `copilot-setup-steps`, en la rama por defecto. Instala SDK y dependencias de forma determinista antes de que el agente empiece | M3-R8 |
| ★★★ | Agente en CI con Copilot CLI | `npm install -g @github/copilot`; `copilot -p "…"`; `--agent NOMBRE`; `--no-ask-user`; `--allow-tool='shell(git:*)'`; `--deny-tool` prevalece. Con el `GITHUB_TOKEN` hace falta `copilot-requests: write` | M3-R9 |
| ★★ | Servidor MCP de GitHub integrado | Activo por defecto en el cloud agent, solo lectura y solo el repositorio actual. Más alcance: PAT en `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN` o una GitHub App | M3-R6 |
| ★★ | Firewall del cloud agent | Filtra lo que lanza la herramienta Bash; **no** filtra a los servidores MCP configurados | M3-R11 |
| ★★ | Alcance del cloud agent | Solo hace push a su rama `copilot/…`; no aprueba ni fusiona. Repositorios: *Repository access → Selected repositories* en la organización. Rama base: se elige al delegar (`gh agent-task create … --base RAMA`) | M3-R7 |
| ★★ | Contexto de ejecución | El sistema que ejecuta (cloud agent o workflow) fija repositorio, rama, aislamiento y permisos; el custom agent solo fija herramientas, foco e instrucciones | M3-R7 |
| ★★ | Disparadores | Eventos, `workflow_dispatch` (fichero en la rama por defecto; `gh workflow run FICHERO --ref RAMA`) o la API. `repository_dispatch` para sistemas externos | M3-R3 |
| ★★ | Errores, reintentos y escalado | Fallo rápido: nada de `continue-on-error: true` en pasos del agente. Reintentos acotados que **siguen fallando** al final. Escalado: job con `needs` + `if: ${{ failure() }}` que pide revisión. Rollback: revertir el PR | M3-R10 |
| ★★ | GitHub Agentic Workflows | Markdown + frontmatter, compilado a `.lock.yml` (se confirman los dos). Agente con permisos de solo lectura; toda escritura como `safe-outputs` | M3-R1 |
| ★★ | Secretos frente a variables | Secretos y variables de Agents como variables de entorno; en un *cloud sandbox* solo llegan los secretos. `copilot-setup-steps.yml` no se aplica a sesiones en *cloud sandbox* | M3-R4 |
| ★ | Secuencia por API | Leer la ref de la base → crear la ref de la rama → crear o actualizar el contenido (commit) → crear el PR. Autenticación: PAT, token de GitHub App o `GITHUB_TOKEN` | M3-R12 |
| ★ | Redirigir una sesión en curso | Prompt de seguimiento en la caja bajo el log de la sesión; después de la sesión, `@copilot` en un comentario del PR | M3-R7 |
| ★ | Límites de la sesión | Máximo 59 minutos cuando el agente corre en Actions | M3-R8 |

---

## 4. Preguntas probables y cómo se resuelven

1. **(Drop-down YAML)** Job que comenta en el PR falla con `Resource not accessible by integration`. → Añadir `pull-requests: write` **a ese job** (y repetir `contents: read` si hace checkout). Trampas: `write-all`, un PAT.
2. **(Serie Sí/No)** Server1 exige una API key en la cabecera `Authorization`. Soluciones: secreto de Actions (No) · secreto de Agents `COPILOT_MCP_SERVER1_KEY` referenciado en `headers` (Sí) · la clave literal en el JSON (No, queda en el repositorio).
3. **(Opción única)** El agente debe poder usar solo dos herramientas de un servidor MCP. → Listarlas en `tools`. Trampa: `["*"]` o confiar en una instrucción.
4. **(Opción única)** Los desarrolladores deben descubrir los servidores aprobados sin bloquear todavía nada. → *MCP Registry URL* + **Allow all**.
5. **(Statements)** **Registry only** limita al cloud agent (No) · bloquea los *connectors* (Sí) · el firewall del cloud agent filtra a los servidores MCP (No).
6. **(Drop-down YAML)** Completa `copilot-setup-steps.yml` para instalar .NET 9. → Ruta `.github/workflows/copilot-setup-steps.yml`, job `copilot-setup-steps`, `contents: read`.
7. **(Drop-down CLI)** Ejecutar el custom agent `security-reviewer` en CI sin interacción. → `copilot --agent security-reviewer -p "…" --no-ask-user`.
8. **(Opción única)** Un PR abierto por un workflow con el `GITHUB_TOKEN` no tiene checks en marcha. → Los eventos del `GITHUB_TOKEN` no disparan runs automáticamente (hoy, en GitHub.com, quedan esperando **Approve workflows to run**). Para que corran solos, crear el PR con un token de GitHub App. Si una pregunta antigua da por hecho que "no se crea ningún run", responde con la misma regla: el `GITHUB_TOKEN` no arranca CI por sí solo.
9. **(Serie Sí/No)** "El agente nunca debe hacer push a `main`", y el job usa un PAT: ruleset sin *bypass* (Sí) · instrucción (No) · `contents: read` (No).
10. **(Drop-down YAML)** Job de escalado que pide revisión si falla el agente. → `needs: run-agent`, `if: ${{ failure() }}`, `gh pr edit … --add-reviewer`.
11. **(Opción única)** Un agente en `pull_request` debe hacer commit en la rama del PR y el push falla con "not currently on a branch". → `actions/checkout` con `ref: ${{ github.head_ref }}` y `contents: write`.
12. **(Opción única)** Limitar el cloud agent a tres repositorios de la organización. → *Repository access → Selected repositories*.

---

## 5. Código que debes saber completar

Servidor MCP remoto para el cloud agent (configuración MCP del repositorio):

```json
{
  "mcpServers": {
    "server1": {
      "type": "http",
      "url": "https://mcp.contoso.com/mcp",
      "headers": {
        "Authorization": "$COPILOT_MCP_SERVER1_AUTH"
      },
      "tools": ["search_docs", "get_ticket"]
    }
  }
}
```

Servidor MCP local: `"type": "local"`, `command`, `args` y `env` con valores literales o `$COPILOT_MCP_…`. Los nombres referenciados deben empezar por `COPILOT_MCP_`.

Entorno del cloud agent:

```yaml
# .github/workflows/copilot-setup-steps.yml
name: "Copilot Setup Steps"
on:
  workflow_dispatch:

jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-dotnet@v4
        with:
          dotnet-version: '9.0.x'
```

Agente en CI con Copilot CLI:

```yaml
permissions:
  contents: read
  copilot-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - run: npm install -g @github/copilot
      - run: copilot --agent security-reviewer -p "Review the changes in this branch" --no-ask-user --allow-tool='shell(git:*)' --deny-tool='shell(git push)'
        env:
          GITHUB_TOKEN: ${{ github.token }}
```

Ejecución manual:

```yaml
on:
  workflow_dispatch:
```

```bash
gh workflow run agent-task.yml --ref feature/orders
```

Frontmatter de un Agentic Workflow:

```markdown
---
on:
  schedule: daily
permissions:
  contents: read
  issues: read
safe-outputs:
  create-issue:
    title-prefix: "[daily-status] "
---
Summarize the open issues and pull requests for the maintainers.
```

---

## 6. Trampas habituales

- `permissions: contents: read` "para que no haga push" cuando el job tiene un PAT.
- Poner el secreto del servidor MCP en los secretos de **Actions**.
- Confiar en **Registry only** para el cloud agent.
- Omitir `tools` en la configuración MCP o en un custom agent pensando que es lo seguro: es lo más amplio (y en MCP es obligatorio).
- Un bucle de reintentos que acaba en verde aunque todos los intentos fallen.
- `continue-on-error: true` en el paso del agente.
- Confundir `repository_dispatch` (evento externo) con `workflow_dispatch` (ejecución manual).

---

## 7. Lo que Learn dice mal (no respondas según Learn)

- Describe el MCP local vía `localhost`; el transporte local habitual es `stdio`.
- Su bucle de reintentos termina en verde aunque haya fallado.
- Invoca la CLI con `npx @github/copilot-cli` y sin `copilot-requests: write`; el paquete es `@github/copilot`.
- "Agents don't execute on your machine" solo vale para el cloud agent y Agentic Workflows, no para VS Code ni Copilot CLI.
- Unas unidades dicen que el agente no crea el PR y otras que sí; según Docs, el cloud agent abre un PR borrador.
- "Solo accede al repositorio en el que trabaja" vale para sesiones en Actions; las de *cloud sandbox* pueden trabajar con varios repositorios.

---

## 8. Autoevaluación (sin apuntes)

1. Escribe un `mcpServers` remoto con cabecera de autenticación y dos herramientas.
2. ¿Dónde se guarda el secreto y qué prefijo necesita?
3. ¿Qué cubre y qué no cubre el firewall del cloud agent?
4. ¿Qué diferencia hay entre **Allow all** y **Registry only**, y a qué superficies se aplican?
5. Tres requisitos del fichero `copilot-setup-steps.yml`.
6. ¿Qué eventos del `GITHUB_TOKEN` sí disparan workflows, y qué pasa hoy con un PR que crea un workflow con ese token?

## 9. Práctica en el Exam Room

Learn mode, unidades `M3-U2` a `M3-U5`: 32 pantallas en los exámenes 1 a 3. Añade las lecciones `M2-U7` (herramientas, MCP y hooks).

## Fuentes

- [Learn · Tooling, MCP, and Agent Execution Environments](https://learn.microsoft.com/en-us/training/modules/agent-tooling-mcp-execution-environments/)
- [Configure MCP servers for Copilot cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
- [Configure secrets and variables for Copilot cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)
- [Customize the agent environment](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)
- [Restrict MCP based on a registry](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/restrict-based-on-registry) · [MCP private registry enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)
- [Customize the firewall](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)
- [Use Copilot CLI in Actions](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli-in-actions) · [CLI programmatic reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-programmatic-reference)
- [GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token) · [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Manually run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)
- [Use cloud agent from the CLI](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-from-cli)
- [GitHub Agentic Workflows · How they work](https://github.github.com/gh-aw/introduction/how-they-work/)
