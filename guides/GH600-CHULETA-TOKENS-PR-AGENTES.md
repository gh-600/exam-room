# GH-600 · Chuleta · Tokens, PR de agentes y workflows

Resumen para memorizar de lo repasado el 14 de diciembre de 2026. Comprobado en el código fuente de GitHub Docs de esa fecha. Complementa a las guías [M3](GH600-GUIA-EXAMEN-M3.md) y [M6](GH600-GUIA-EXAMEN-M6.md).

**Regla madre:** los agentes **proponen** (rama, commits, PR); las personas y la política **aceptan** (aprobar, fusionar, desplegar).

---

## 1. Las credenciales y cómo se comportan

| Credencial | Quién la crea | Actúa como | Alcance | Duración | ¿Sus eventos disparan workflows? |
|---|---|---|---|---|---|
| `GITHUB_TOKEN` | GitHub, en cada **job** | `github-actions[bot]` | Solo el repositorio del workflow | El job (máx. 24 h) | **No**, salvo `workflow_dispatch` y `repository_dispatch`. En PR: runs en **approval-required** |
| Token de **GitHub App** | Tu workflow (`actions/create-github-app-token@v3`) | `tu-app[bot]` | Repos donde está instalada, con sus permisos | 1 hora | **Sí** |
| **PAT** | Una persona | Esa persona | Todo lo que ella puede | Hasta su caducidad | **Sí** |
| Token de **Copilot cloud agent** | GitHub | Copilot | Una sola rama del repositorio | — | — (sus PR: workflows esperan **Approve and run workflows**) |

---

## 2. `GITHUB_TOKEN` en cinco reglas

1. **El valor no se configura**: GitHub lo genera por job y se ve como `***`. Se usa como `${{ github.token }}` o `${{ secrets.GITHUB_TOKEN }}`.
2. **Permisos por capas**: ajuste por defecto (empresa → organización → repositorio) < `permissions:` del workflow < `permissions:` del job.
   - Un bloque de job **sustituye** al del workflow; no se fusionan.
   - **Lo que no listas pasa a `none`.**
3. **El valor por defecto no es un techo**: quien tiene escritura puede pedir más en el YAML. El control real es revisar `.github/workflows/` con CODEOWNERS y **Require review from Code Owners**.
4. **Fork PR**: los permisos de escritura se convierten en lectura.
5. **`permissions` solo limita el `GITHUB_TOKEN`**: un PAT en el job conserva todo su acceso. El ruleset se comprueba en el servidor y aplica a todos, salvo a quien esté en *bypass*.

Scopes a recordar: `contents`, `pull-requests`, `security-events`, `id-token: write|none` (OIDC), `copilot-requests: write|none`.

---

## 3. ¿Quién crea el PR?

| Camino | Quién escribe en GitHub | Identidad del PR | CI del PR |
|---|---|---|---|
| **Copilot cloud agent** | Copilot, solo en su rama | Copilot | Espera **Approve and run workflows** (ajuste por defecto) |
| **Workflow** + `GITHUB_TOKEN` | El workflow | `github-actions[bot]` | Espera **Approve workflows to run** |
| **Workflow** + token de GitHub App | El workflow | La app | **Arranca solo** ✓ |
| **Agente en un workflow** (`copilot -p "…crea el PR"`) | El propio agente | La credencial que le des | Según esa credencial |

- **Patrón seguro** (*safe outputs*): el agente sin permisos de escritura produce un artefacto, y un job aparte con el token de la app aplica el cambio y abre el PR. Docs recomienda GitHub Agentic Workflows en lugar de llamar a `copilot` directamente.
- **Nunca**: que un workflow o un agente **apruebe** o **fusione**.

---

## 4. Casilla **Allow GitHub Actions to create and approve pull requests**

- Settings → Actions → General → *Workflow permissions* (repositorio, organización, empresa).
- **Una casilla para dos cosas**: crear **y** aprobar PR con el `GITHUB_TOKEN`.
- Por defecto: **desactivada** en repositorios personales nuevos; en organizaciones se hereda.
- No afecta a un PAT ni a un token de app.
- Impedir que *los workflows* aprueben → **desactivarla**: vale para todos los workflows, presentes y futuros. Editar un fichero solo arregla ese fichero.
- ¿Algún workflow crea PR con el `GITHUB_TOKEN`? Al desactivarla se rompe → que abra el PR con un **token de GitHub App**.

---

## 5. Copilot cloud agent: barreras de serie

- Hace push a **una sola rama**: una `copilot/…` nueva o, con `@copilot` en un PR existente, la rama de ese PR. No ejecuta `git push` directamente.
- **No puede** marcar el PR como listo, ni aprobar, ni fusionar.
- Está sujeto a los rulesets y checks obligatorios como cualquier desarrollador.
- **Quien pidió el PR no puede aprobarlo**. Si el PR no está atribuido a una persona, hace falta **una aprobación más** (si el repo ya exige al menos una).
- Workflows del PR: esperan **Approve and run workflows** (opción **Require approval for workflow runs**, activada por defecto).
- Commits firmados, con Copilot como autor y quien lo lanzó como coautor; cada mensaje enlaza al log de la sesión.
- Corregir el rumbo: **sesión en marcha → *steering*** (caja bajo el log). **Sesión terminada → `@copilot`** en el PR.
- Lanzarlo por API o `gh agent-task create` exige un **token de usuario** (PAT, OAuth o *user-to-server*). El `GITHUB_TOKEN` no sirve.
- `copilot-setup-steps.yml`: sus `permissions` afectan solo a los pasos de preparación; "Copilot will be given its own token". El job admite como máximo 59 minutos.

---

## 6. ¿Cuándo espera aprobación un workflow de PR?

| Situación | ¿Espera? |
|---|---|
| Rama del mismo repositorio, autor con escritura | No |
| Fork en repo público | Según la política: por defecto, **primeros colaboradores** |
| Fork en repo privado | Si está activado **Require approval for fork pull request workflows** |
| PR de **Copilot cloud agent** | Sí, por defecto |
| PR creado o actualizado por un workflow con el `GITHUB_TOKEN` | Sí (GitHub.com) |

- Aprueba cualquier usuario con **escritura**.
- No confundir con los **revisores de un environment**: esos aprueban un *job* de despliegue, no el arranque del CI.

---

## 7. Copilot CLI en GitHub Actions

```yaml
permissions:
  contents: read
  copilot-requests: write        # solo admite write o none
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - run: npm install -g @github/copilot
      - run: copilot -p "Review this branch" --no-ask-user --allow-tool='shell(git:*)'
        env:
          GITHUB_TOKEN: ${{ github.token }}
```

- Con solo `contents: read`, falla: `copilot-requests` pasa a `none`.
- Política de organización: **Allow use of Copilot CLI billed to the organization**, activada por defecto si Copilot CLI está habilitado.
- **Quién paga**:
  - `GITHUB_TOKEN` en repositorio de organización → la **organización**;
  - repositorio personal → el asiento del dueño;
  - PAT → el asiento de quien lo creó.
- La CLI busca su token en este orden: `COPILOT_GITHUB_TOKEN` → `GH_TOKEN` → `GITHUB_TOKEN`.
- Con `-p`, toda herramienta que no esté permitida con `--allow-tool` se **deniega**. `--deny-tool` prevalece.

---

## 8. Checkout en un evento `pull_request`

- `github.ref` = `refs/pull/<N>/merge`: un **commit de ensayo** (rama del PR + `main`), que no es una rama.
- `actions/checkout` lo descarga en **detached HEAD**.
  - `git push` → `fatal: You are not currently on a branch.`
  - `git push origin HEAD:rama` funciona, pero arrastra `main` a tu rama.
- Para hacer push: `ref: ${{ github.head_ref }}` y `contents: write`.
- `github.head_ref` = rama de **origen**; `github.base_ref` = rama de **destino**. Solo existen en `pull_request` y `pull_request_target`.
- Último commit de la rama, sin merge: `github.event.pull_request.head.sha`.
- Fork: `head_ref` es una rama del fork y el token es de solo lectura, así que no hay push.
- Con conflictos de merge, los workflows `pull_request` no se ejecutan.
- Un check de `workflow_dispatch` o `workflow_run` **no cuenta** para un check obligatorio del PR. Solo cuentan los de `push`, `pull_request`, `pull_request_review`, `pull_request_target`, `deployment` y `deployment_status`.

---

## 9. Pasar datos entre jobs

```yaml
jobs:
  plan:
    outputs:
      risk: ${{ steps.classify.outputs.risk }}       # publica la salida del paso
    steps:
      - id: classify
        run: echo "risk=low" >> "$GITHUB_OUTPUT"     # salida del PASO
  implement:
    needs: plan
    if: ${{ needs.plan.outputs.risk == 'low' }}
```

- `$GITHUB_OUTPUT` es un fichero **por paso**. No hay que declarar nada para usarlo dentro del mismo job (`steps.<id>.outputs.<x>`).
- Para otro job hace falta el bloque `outputs:` del job, que se evalúa **al terminar el job**, más `needs`.
- `GITHUB_ENV` y el contexto `steps` no salen del job. El contexto `jobs` solo existe en workflows reutilizables.
- Un nombre mal escrito da **cadena vacía**, sin error.
- Valores cortos → `outputs` (1 MB por job, 50 MB por run). Ficheros → `upload-artifact` y `download-artifact`.

---

## 10. MCP: registro, política y configuración

| Pieza | Qué hace | Dónde |
|---|---|---|
| **Registro** | Catálogo: hace descubribles los servidores aprobados | URL en **MCP Registry URL** (una por organización o empresa; un registro activo por usuario) |
| **Allow all** | Sin restricciones; el registro solo informa | Políticas de Copilot |
| **Registry only** | Solo corre lo del registro (locales con el ID exacto) y **bloquea los *connectors*** | Políticas de Copilot |
| **Configuración MCP** | Qué servidores tiene el agente y cómo arrancan | IDE `.vscode/mcp.json` · CLI `~/.copilot/mcp-config.json` · cloud agent: Settings → Copilot → MCP servers |

- La política de registro aplica en **IDE y Copilot CLI**, **no en el cloud agent**.
- En el cloud agent:
  - `tools` es **obligatorio** y funciona como lista blanca (`["*"]` = todas);
  - los secretos van en **Agents**, con prefijo `COPILOT_MCP_`, referenciados como `$COPILOT_MCP_X`.
- Limitar herramientas por agente:
  - custom agent: `tools: ["servidor/herramienta"]`;
  - Copilot SDK: `mcpServers` dentro del agente.
- La comprobación es por nombre o ID, así que se puede eludir editando ficheros. Si hay asientos con políticas distintas, gana **Registry only**.

---

## 11. SARIF y escaneo de terceros

- `github/codeql-action/upload-sarif@v4` con `sarif_file`; el job necesita **`security-events: write`** (y `actions: read` en repos privados).
- `scanner … || true`, para que el escáner no pare el job antes de subir.
- `category` separa varios análisis del mismo commit.
- **Subir no bloquea**: para bloquear el merge, regla de ruleset **Require code scanning results** con umbrales.

---

## 12. Distractores que se repiten

- **Una instrucción al agente** → orienta, no impone.
- **`contents: read` con un PAT en el job** → no limita el PAT.
- **Agente o bot en la lista de *bypass*** → se salta todas las reglas.
- **`write-all`, `continue-on-error: true`, `pull_request_target`** → aflojan controles.
- **Abrir el PR como borrador para que arranque el CI** → marcarlo como listo con el mismo token sigue siendo un evento del `GITHUB_TOKEN`.
- **`actions: write` / `checks: write` / `contents: write`** como arreglo de un permiso concreto → casi nunca es el scope correcto.
- **Registry only para limitar al cloud agent** → no aplica.
- **`@copilot` cuando la sesión sigue en marcha** → lo correcto es *steering*.
- **`upload-artifact` para resultados SARIF** → no crea alertas.

## Fuentes

- [GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token) · [Workflow syntax · permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions) · [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
- [Risks and mitigations for Copilot cloud agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) · [Managing and tracking agents](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/manage-and-track-agents) · [Use cloud agent via the API](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-via-the-api)
- [Using Copilot CLI in GitHub Actions](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli-in-actions) · [Copilot CLI in GitHub Actions: billing](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/copilot-cli-in-github-actions)
- [Contexts](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts) · [Passing information between jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/pass-job-outputs) · [Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
- [Restrict MCP based on a registry](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/restrict-based-on-registry) · [MCP private registry enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement) · [Configure MCP servers for cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
- [Uploading a SARIF file](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/integrate-with-existing-tools/upload-sarif-file) · [Set code scanning merge protection](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/set-merge-protection)
