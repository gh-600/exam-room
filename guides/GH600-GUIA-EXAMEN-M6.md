# GH-600 · Guía de examen · M6 · Governance, guardrails, and operations

**Dominio:** D6 · Guardrails and accountability · 10–15 % → **5–8 preguntas** de 52. Pesa poco como dominio, pero sus controles (permisos, rulesets, environments, hooks) aparecen también en preguntas de D1, D2 y D5.
**Unidades:** U2 Autonomía basada en riesgo · U3 Imponer gobierno con controles de GitHub · U4 Flujos con personas · U5 Controlar las capacidades del agente · U6 Acciones observables, trazables y auditables · U7 Gobierno operativo y fiabilidad.

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

Que pongas el control **justo donde reduce riesgo** y en ningún otro sitio: personas en las decisiones (merge, despliegue, secretos), plataforma imponiendo el resto, y evidencia de todo. Muchas preguntas tienen dos restricciones a la vez: "mínimo privilegio" y "sin frenar la entrega".

Viñetas del study guide: clasificar acciones por riesgo operativo, de seguridad y de cumplimiento · asignar niveles de autonomía · identificar las acciones que requieren juicio humano · mantener la velocidad quitando aprobaciones que no reducen riesgo · bloquear acciones que violan políticas de seguridad, cumplimiento o Responsible AI · autorización explícita para cambios irreversibles o sensibles · mínimo privilegio en permisos y contextos de ejecución · trazabilidad y responsabilidad.

---

## 2. Reglas clave para el examen

Las reglas que más deciden respuestas en este módulo. Su código aparece en la columna *Reglas* de los temas más probables y en el [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

- **M6-R1 · Mínimo privilegio por job.** Lectura por defecto, escritura solo donde se escribe, trabajo de alto y bajo riesgo en jobs separados. `id-token: write` es para OIDC y no concede escritura.
- **M6-R2 · Autonomía según el riesgo.** Solo lectura · solo propone (rama y PR) · ejecuta con guardrails (tests, staging) · ejecución autorizada por una persona (producción, workflows, secretos).
- **M6-R3 · Personas donde reducen riesgo.** Merge, despliegue y acceso a secretos. Lectura, búsqueda y checks rutinarios se automatizan: aprobarlo todo entrena a aprobar sin mirar.
- **M6-R4 · Secretos críticos en un environment.** Secreto del environment + revisores obligatorios: el job no lo lee hasta la aprobación. *Prevent self-review*. Un nombre que no existe crea un environment sin protección.
- **M6-R5 · Rulesets sin bypass para agentes.** PR, aprobaciones, code owners, checks, *Block force pushes* y *Dismiss stale approvals*. Quien está en la lista de bypass se salta todo.
- **M6-R6 · Hooks que deniegan son imposición.** `preToolUse` con `deny`; registrar no basta.
- **M6-R7 · Acciones de terceros: lista y SHA.** Política selectiva y pin a un SHA completo de 40 caracteres. Un tag (`@v2`) se puede mover.
- **M6-R8 · Los workflows no aprueban PR.** La casilla *Allow GitHub Actions to create and approve pull requests* manda; `pull-requests: write` no basta para crear ni aprobar. Quien pidió el PR a Copilot no puede aprobarlo.
- **M6-R9 · Evidencia ausente = fallo.** Un check obligatorio falla sin el informe; artefactos retenidos para auditorías. Commits del cloud agent con coautor y enlace a la sesión.
- **M6-R10 · El gobierno deriva.** Renombrar o quitar un check obligatorio es alto riesgo. Revisión periódica de permisos, rulesets, CODEOWNERS y revisores.

---

## 3. Temas más probables

| Prob. | Tema | Regla para responder | Reglas |
|---|---|---|---|
| ★★★ | Mínimo privilegio con `permissions` (testimonio) | Lectura por defecto en el workflow, escritura solo en el job que escribe. `pull-requests: write` es una capacidad elevada. Separar en jobs distintos el trabajo de alto y bajo riesgo | M6-R1 |
| ★★★ | `id-token: write` y OIDC (testimonio) | Permite pedir un token OIDC para federarse con la nube (p. ej. Azure) sin secretos de larga duración. No concede escritura sobre ningún recurso | M6-R1 |
| ★★★ | Hooks para bloquear (testimonio) | `preToolUse` que deniega es imposición; registrar o avisar no bloquea. En el cloud agent: `.github/hooks/*.json` en la rama por defecto | M6-R6 |
| ★★★ | Niveles de riesgo (U2) | Bajo (docs, formato) → automatización completa · Medio (dependencias, refactorizaciones seguras) → PR + checks obligatorios · Alto (infra, workflows) → CODEOWNERS + aprobaciones explícitas + checks más fuertes · Crítico (despliegue a producción, secretos de producción) → environment + revisores explícitos + evidencia de auditoría | M6-R2 |
| ★★★ | Personas en los puntos de decisión | Merge, despliegue y acceso a secretos. Análisis, formato y checks rutinarios sin aprobación: aprobar todo añade fricción y entrena a aprobar sin mirar | M6-R3 |
| ★★ | Environments | Revisores obligatorios (hasta 6; basta con 1) · **Prevent self-review** · *wait timer* · ramas de despliegue · los secretos del environment solo llegan a los jobs que lo referencian, tras pasar las reglas. Un nombre que no existe crea un environment sin protección | M6-R4 |
| ★★ | Rulesets para `main` | Requerir PR, aprobaciones, revisión de code owners y checks; **Block force pushes** y **Restrict deletions** (seleccionadas por defecto). Nadie del agente en la lista de *bypass* | M6-R5 |
| ★★ | Imposición en capas | Antes de la acción: permisos · durante: checks · después: logs y artefactos. "Si la plataforma no lo impone, es opcional" | M6-R1, M6-R5, M6-R9 |
| ★★ | Deriva del gobierno | Renombrar o quitar un check obligatorio es alto riesgo: "si los checks derivan, el gobierno deriva" | M6-R10 |
| ★★ | Acciones de terceros | Política selectiva (organización + lista de acciones permitidas) y **Require actions to be pinned to a full-length commit SHA**. Solo las de la organización bloquea también `actions/checkout` | M6-R7 |
| ★★ | Workflows que aprueban PR | **Allow GitHub Actions to create and approve pull requests** decide si el `GITHUB_TOKEN` puede crear y aprobar PR | M6-R8 |
| ★★ | Trazabilidad del cloud agent | Commits con Copilot como autor y quien inició la tarea como coautor; firmados; cada mensaje enlaza al log de la sesión. Los comentarios de usuarios sin escritura nunca llegan al agente. Quien pidió el PR no puede aprobarlo | M6-R9, M6-R8 |
| ★★ | "Evidencia ausente = fallo" | Lo que no se puede auditar no se fusiona. Artefactos accesibles y retenidos lo suficiente para auditorías | M6-R9 |
| ★ | Cadencia de gobierno | Semanal: runs fallidos y violaciones · mensual: permisos de workflows y alcance de secretos · trimestral: rulesets, CODEOWNERS, revisores de environments, retención | M6-R10 |
| ★ | Patrones de fallo de gobierno | Aprobaciones de trámite → mejor evidencia, CODEOWNERS, PR pequeños · permisos excesivos → mínimo privilegio + environments + permisos por job · vías de *bypass* → rulesets y restricción de push · sin rastro → artefactos y workflows *evidence-first* | M6-R5, M6-R10 |
| ★ | Responsible AI | *Application card* de los agentes de Copilot: limitaciones, revisión humana, trazabilidad | M6-R2 |

---

## 4. Preguntas probables y cómo se resuelven

1. **(Drop-down YAML)** Dos jobs: `analyze` (lee) y `publish` (escribe y actualiza el PR). → `permissions: contents: read` en el workflow; en `publish`, `contents: write` y `pull-requests: write`.
2. **(Opción única)** Un job ejecuta el agente y después despliega con el secreto de producción. → Separar: job de análisis sin environment y job de despliegue que referencia `production`. Trampa: añadir revisores (tras aprobar, el agente corre con el secreto).
3. **(Selección de dos)** ¿Qué acciones requieren aprobación humana? → Desplegar a producción y el job que lee el secreto de producción. No: buscar, formatear, tests unitarios.
4. **(Opción única)** Un revisor obligatorio lanzó un despliegue y lo aprobó él mismo. → **Prevent self-review**. Trampas: *wait timer*, más revisores.
5. **(Opción única)** Diff de una línea en un workflow que el agente clasifica como bajo riesgo. → Alto riesgo por la ruta.
6. **(Serie Sí/No)** Bloquear `terraform destroy`: instrucción (No) · hook `preToolUse` en `.github/hooks/` de la rama por defecto (Sí) · hook en `~/.copilot/hooks/` (No).
7. **(Drop-down YAML)** Despliegue a Azure sin secretos de larga duración. → `id-token: write` en el job y `azure/login` con `client-id`, `tenant-id`, `subscription-id`.
8. **(Selección de dos)** Nadie sin *bypass* puede reescribir el historial de `main` ni borrarla. → **Block force pushes** y **Restrict deletions**. Trampa: *Require linear history*.
9. **(Selección de dos)** Reducir el riesgo de acciones de terceros manteniendo `actions/checkout`. → Política selectiva + fijar a SHA completo.
10. **(Opción única)** Un check obligatorio se renombró y un admin lo quitó del ruleset para desbloquear. → Exigir el nombre nuevo y pasar los cambios de workflows por revisión de code owners.
11. **(Statements)** Cadencia: permisos y secretos mensual (Sí) · revisores de environment semanal (No, trimestral) · runs fallidos semanal (Sí).
12. **(Opción única)** La política de gobierno exige revisión de plataforma en `.github/workflows/`, pero no hay CODEOWNERS. → CODEOWNERS para esa ruta + **Require review from Code Owners** en el ruleset.

---

## 5. Código que debes saber completar

Mínimo privilegio por job:

```yaml
permissions:
  contents: read

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - run: ./scripts/analyze.sh

  publish:
    needs: analyze
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
    steps:
      - uses: actions/checkout@v5
      - run: ./scripts/publish.sh
```

Despliegue con OIDC y environment protegido:

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: production
    permissions:
      id-token: write
      contents: read
    steps:
      - uses: azure/login@<full-length-commit-sha>
        with:
          client-id: ${{ secrets.AZURE_CLIENT_ID }}
          tenant-id: ${{ secrets.AZURE_TENANT_ID }}
          subscription-id: ${{ secrets.AZURE_SUBSCRIPTION_ID }}
```

Ruta sensible con propietario obligatorio (además, activar **Require review from Code Owners** en el ruleset):

```text
# .github/CODEOWNERS
*                    @org/developers
/.github/workflows/  @org/platform-team
/.github/hooks/      @org/platform-team
/infra/              @org/platform-team
```

---

## 6. Trampas habituales

- Añadir al agente o al bot de releases a la lista de *bypass* "para que pueda fusionar": se salta todas las reglas.
- `write-all` porque "funciona".
- Más revisores como solución universal: no impide la autoaprobación ni protege un secreto que el agente ya puede leer.
- Mover un secreto del environment a los secretos del repositorio: lo ve cualquier job, sin aprobación.
- Una auditoría periódica no evita el problema de hoy.
- Fijar acciones a una etiqueta (`@v2`) en lugar de a un SHA completo.

---

## 7. Lo que Learn dice mal (no respondas según Learn)

- U4: "serializa" los despliegues con `cancel-in-progress: true`, que en realidad **cancela** el despliegue en curso.
- U3–U4: el JSON del hook, el workflow que comprueba `github-copilot[bot]` y el comando `copilot agent run … --allow-tool 'read,search'` son ilustrativos o no existen. Copilot CLI usa `copilot` con `--allow-tool`, `--deny-tool` y `--allow-all-tools`.
- La *application card* de Docs aún menciona secretos en el environment `copilot`; los secretos del cloud agent están hoy en el entorno de **Agents**.

---

## 8. Autoevaluación (sin apuntes)

1. Los cuatro niveles de riesgo con un ejemplo y su control.
2. ¿Dónde pondrías personas y dónde no, en un flujo con búsqueda, formato, tests, merge, despliegue y acceso a secretos?
3. ¿Qué hace exactamente `id-token: write`?
4. Tres ajustes de un environment que cambian quién aprueba o cuándo.
5. Dos reglas de ruleset que protegen el historial y la existencia de `main`.
6. ¿Qué datos de trazabilidad añade el cloud agent a cada commit?

## 9. Práctica en el Exam Room

Learn mode, unidades `M6-U2` a `M6-U7`: 32 pantallas en los exámenes 1 a 3.

## Fuentes

- [Learn · Governance, guardrails, and operations](https://learn.microsoft.com/en-us/training/modules/governance-guardrails-operations/)
- [Deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) · [Manage environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect) · [OIDC in Azure](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-azure)
- [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) · [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
- [Hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference)
- [Responsible use: agents](https://docs.github.com/en/copilot/responsible-use/agents) · [Risks and mitigations](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)
