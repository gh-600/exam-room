# GH-600 · Chuleta · Acceso a servidores MCP y herramientas

Resumen para memorizar. Comprobado en el código fuente de GitHub Docs del 14 de diciembre de 2026. Complementa a la guía [M3](GH600-GUIA-EXAMEN-M3.md) (reglas M3-R5 y M3-R6) y a la [chuleta de tokens](GH600-CHULETA-TOKENS-PR-AGENTES.md).

**Regla madre:** hay dos preguntas distintas. **A) ¿Qué servidores pueden ejecutarse?** (política). **B) ¿Qué puede hacer el agente con ellos?** (herramientas, credenciales, red). Solo bloquea lo que la plataforma aplica a todos; una instrucción o una configuración local orienta (M1-R1).

---

## 1. Mapa por superficie

### IDE (VS Code, Visual Studio, JetBrains, Eclipse, Xcode)

| Aspecto | Cómo es |
|---|---|
| Dónde se configuran los servidores | `mcp.json` (p. ej. `.vscode/mcp.json`) |
| Registro (URL + Registry only) | Sí (versión mínima según IDE) |
| Lista `allowedMcpServers` / `deniedMcpServers` | Según cliente (VS Code y JetBrains sí) |
| Permisos de herramientas | Según el cliente (no detallado aquí) |
| Credenciales | Las del usuario |

### Copilot CLI

| Aspecto | Cómo es |
|---|---|
| Dónde se configuran los servidores | `~/.copilot/mcp-config.json`, `.mcp.json` o `.github/mcp.json` del repo (carpeta de confianza), `--additional-mcp-config` |
| Registro (URL + Registry only) | Sí (v1.0.11+) |
| Lista `allowedMcpServers` / `deniedMcpServers` | Sí |
| Permisos de herramientas | `--allow-tool`, `--deny-tool` |
| Credenciales | Las del usuario. En Actions, `GITHUB_TOKEN` con `copilot-requests: write` |

### Cloud agent

| Aspecto | Cómo es |
|---|---|
| Dónde se configuran los servidores | Ajustes del repo → Copilot → **MCP servers** (JSON `mcpServers`), y `mcp-servers` en el perfil de un custom agent |
| Registro (URL + Registry only) | **No** |
| Lista `allowedMcpServers` / `deniedMcpServers` | Sí en **sandbox**. **No** en el cloud agent sobre **Actions** |
| Permisos de herramientas | `tools` en la config MCP y en el custom agent |
| Credenciales | **Agents secrets** `COPILOT_MCP_*` (no los de Actions) |

La política **MCP servers in Copilot** (activar o desactivar MCP) se admite en **todas** las superficies, incluidos el cloud agent y el code review.

---

## 2. Las capas de control, de fuera a dentro

1. **¿Se permite MCP?** Política **MCP servers in Copilot** (empresa u organización).
2. **¿Qué servidores?**
   - **Lista de permitidos y denegados** en `copilot/managed-settings.json` de un repositorio `.github-private`. Es el método **recomendado**: GA, coincidencia por **nombre, URL o comando**.
   - **Registro** (URL + *Allow all* / *Registry only*): *public preview*, coincidencia más débil (nombre o ID; el usuario puede saltársela editando su configuración).
3. **¿Qué herramientas de cada servidor?** Campo `tools` (config MCP del repo, custom agent) o `--allow-tool` / `--deny-tool` en el CLI.
4. **¿Con qué credenciales?** Agents secrets, PAT *fine-grained*, GitHub App.
5. **¿A qué red?** Cortafuegos del cloud agent.
6. **¿Y justo antes de cada llamada?** Hook `preToolUse` con `deny`.

---

## 3. Lista frente a registro

| | Lista (ajustes gestionados) | Registro |
|---|---|---|
| Qué hace | Bloquea lo que no está en `allowedMcpServers` y lo que está en `deniedMcpServers` | Catálogo descubrible. Con *Registry only*, solo corren servidores del registro |
| Coincidencia | Nombre, URL o comando | Nombre o ID exactos (los locales deben estar en el registro con el ID exacto) |
| Cloud agent | Solo en sandbox | **No** |
| Notas | `deniedMcpServers` gana a `allowedMcpServers` | *Allow all* **no bloquea**. *Registry only* **bloquea los connectors** de Copilot. Con varios niveles, gana el más restrictivo |

Para el cloud agent sobre Actions, la tabla de superficies no admite ni la lista ni el registro. Ahí mandan: la config MCP del repo (quién puede editarla), `tools`, los secretos, el cortafuegos y los hooks.

**Trampa de la lista:** `allowedMcpServers` / `deniedMcpServers` aplican a servidores de los ajustes de **usuario y repositorio**, pero **no** a los definidos en **perfiles de custom agents**. Para esos: cortafuegos con los dominios sin permitir.

---

## 4. Servidor MCP de GitHub en el cloud agent

**Por defecto:** activado, con un token de alcance especial: **solo lectura y solo el repositorio actual**.

Más alcance = tres mandos independientes:

| Mando | Controla |
|---|---|
| URL `…/mcp/readonly` | Solo **lectura**. Quitar `/readonly` habilita también herramientas de escritura |
| Cabecera `X-MCP-Toolsets` | **Qué grupos** de herramientas (`repos,issues,pull_requests,actions…`) |
| Secreto `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN` | **A qué datos llega** (más allá del repositorio actual). Mejor un PAT *fine-grained* de solo lectura en repos concretos |

Alternativa: una **GitHub App** con secretos `COPILOT_MCP_GITHUB_APP_ID`, `…_INSTALLATION_ID` y `…_PRIVATE_KEY`.

`/readonly` limita el **tipo** de operación; el PAT limita el **alcance** de datos. No son intercambiables.

---

## 5. Secretos y variables

- Los secretos de **Actions no los ve el cloud agent**. Los de Codespaces y Dependabot tampoco.
- Para MCP, solo están disponibles los **Agents secrets y variables con prefijo `COPILOT_MCP_`** (en organización o repositorio).
- Los `COPILOT_MCP_*` también están en los cloud sandboxes. Los demás Agents secrets solo en entornos de Actions.
- Se referencian como `$COPILOT_MCP_X` o `${COPILOT_MCP_X}`; el nombre referenciado debe empezar por `COPILOT_MCP_`.
- Si el servidor necesita dependencias que el runner no trae (`uv`, `pipx`), instálalas en `copilot-setup-steps.yml`.

---

## 6. `tools` en un custom agent

| `tools` | Resultado |
|---|---|
| Omitido o `["*"]` | Todas, incluidas las de MCP |
| `[]` | Ninguna |
| `["read","edit","search"]` | Solo esas |
| `["servidor/herramienta"]` | Una herramienta de un servidor MCP |
| `["servidor/*"]` | Todas las de ese servidor |
| `["…","agent"]` | Además puede **delegar** en otro custom agent |

- Un nombre que no se reconoce **se ignora**, sin error. Poner el nombre de otro agente no permite delegar: hace falta la herramienta `agent`.
- `disable-model-invocation: true` evita que el agente se elija solo según el contexto. No le quita herramientas.
- No hay en los Docs de GitHub una lista de agentes permitidos para delegar.

---

## 7. Copilot CLI

**Permisos de herramientas:**

```bash
copilot --allow-tool='shell(git:*)' --deny-tool='shell(git push)'
copilot --allow-tool='MyMCP(create_issue)'     # una herramienta de un servidor
copilot --allow-tool='MyMCP'                   # todas las de ese servidor
copilot --deny-tool='write(secret.txt)'
```

- Formato `Tipo(argumento)`. Tipos: `shell`, `write`, `url`, y el nombre del servidor MCP.
- **Deny gana a allow**, incluso con `--allow-all`.
- `--allow-all-tools` no salta las restricciones de empresa ni las reglas de denegación.
- `permissions.disableBypassPermissionsMode: "disable"` en los ajustes gestionados anula `--allow-all`, `--allow-all-tools`, `--allow-all-paths`, `--allow-all-urls` y `--yolo`.

**Servidores:** `--disable-mcp-server NOMBRE`, `--disable-builtin-mcps`, `--additional-mcp-config` (solo esa sesión).

**Prioridad al fusionar servidores con el mismo nombre (de mayor a menor):** `--additional-mcp-config` → servidores de plugins → `.mcp.json` / `.github/mcp.json` → `~/.copilot/mcp-config.json`.

**Confianza por origen:** integrados (alta) · repositorio y `.mcp.json` (media, revisar) · configuración del usuario (responsabilidad del usuario) · remotos (baja, revisar siempre).

---

## 8. Hooks `preToolUse` (cualquier herramienta, MCP incluida)

- En `.github/hooks/*.json` de la rama por defecto: lo ve el cloud agent. `~/.copilot/hooks/` solo afecta a tu CLI.
- Para bloquear, devolver **un solo** JSON `{"permissionDecision":"deny","permissionDecisionReason":"…"}`. Salida vacía o inválida = comportamiento por defecto (no bloquea).
- Salida con código `2`, caída o cualquier código distinto de cero = **deniega** (*fail-closed*). Los **timeouts** son *fail-open*: la llamada sigue.
- `"ask"` se trata como `deny` en el cloud agent.
- Un hook que solo registra o muestra un banner **no bloquea**.

---

## 9. Trampas habituales

- *Registry only* **no** gobierna el cloud agent.
- Guardar el token del MCP en los secretos de **Actions**: el agente no lo ve. Y sin prefijo `COPILOT_MCP_` no sirve para MCP.
- Quitar `/readonly` pensando que da acceso a más repositorios: da **escritura**, no alcance.
- `permissions:` del workflow no limita un PAT.
- La config MCP del repo **define** qué servidores se usan; no impide que otro los añada por un perfil de custom agent.
- Una instrucción del tipo "solo usa estos servidores" **orienta**, no bloquea.
- *Allow all* no es una restricción.
- `allowedMcpServers` no cubre los servidores de los perfiles de custom agents.

---

## 10. Preguntas probables

1. **Restringir los servidores MCP en IDE y CLI para toda la empresa.** → Lista en `managed-settings.json` (recomendado) o registro + *Registry only*.
2. **Mismo objetivo para el cloud agent.** → *Registry only* no sirve. Lista en ajustes gestionados (solo sandbox), config MCP del repo y cortafuegos.
3. **El agente debe leer issues de otro repositorio de la organización, sin escribir.** → `/mcp/readonly` + `X-MCP-Toolsets` + PAT *fine-grained* de solo lectura en `COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`.
4. **El servidor MCP no conecta en el cloud agent; el token está en los secretos de Actions.** → Moverlo a los Agents secrets con prefijo `COPILOT_MCP_`.
5. **Un agente de revisión solo debe usar dos herramientas de un servidor.** → `tools` con `servidor/herramienta` en la config o en el custom agent.
6. **Impedir que el CLI ejecute `git push`, aunque se use `--allow-all`.** → `--deny-tool='shell(git push)'` (deny gana a allow) o un hook `preToolUse`.

---

## 11. Lo que no he podido verificar

- Los requisitos de plan o licencia de los ajustes gestionados (la documentación habla de empresa).
- Qué cloud agent corre en *sandbox* y cuál en *Actions* en tu cuenta. La documentación distingue los dos entornos y la lista solo está soportada en el primero.
- Si existe una propiedad para listar los agentes permitidos para delegar fuera de la documentación de GitHub (por ejemplo, en VS Code).

## Fuentes

- [Configure enterprise allowlist](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)
- [Enterprise managed settings (referencia)](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)
- [Restrict MCP access based on registry](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/restrict-based-on-registry)
- [MCP private registry enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)
- [Supported surfaces for policies](https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies)
- [Configure MCP servers (cloud agent)](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
- [Give access to resources](https://docs.github.com/en/copilot/tutorials/cloud-agent/give-access-to-resources)
- [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- [Hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference)
