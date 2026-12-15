# GH-600 · Guía de examen · M2 · Designing Agent Architecture and SDLC Integration

**Dominio:** D1 · Agent architecture and SDLC · 15–20 % → **8–10 preguntas** de 52.
**Unidades:** U2 Responsabilidades por fase del SDLC · U3 Inputs, outputs y criterios de éxito · U4 Planificación frente a ejecución · U5 Gobierno con pull requests · U6 Workflows fiables y autonomía por riesgo · U7 Controles de operación (hooks, herramientas, observabilidad).

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

Que diseñes **dónde y cuándo** decide una persona y qué parte del trabajo del agente es revisable. Casi todas las preguntas tienen un requisito de riesgo ("high-risk", "must be approved before…") y la respuesta es el control que actúa **en el momento correcto**.

Viñetas del study guide que caen aquí: separar planificación de ejecución · plan estructurado · validar planes · inputs, outputs y criterios de éxito · pasos del agente · antipatrones · artefactos inspeccionables · grado de autonomía y guardrails · intervención humana sin frenar la entrega · impedir que el agente actúe hasta que se revise y apruebe.

---

## 2. Reglas clave para el examen

Las reglas que más deciden respuestas en este módulo. Su código aparece en la columna *Reglas* de los temas más probables y en el [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

- **M2-R1 · El riesgo lo marca la ruta, no el tamaño del diff.** `.github/workflows/`, `infra/`, autenticación y producción son alto riesgo aunque el cambio sea de una línea.
- **M2-R2 · Alto riesgo → plan-first.** Una persona valida el plan antes de escribir código. En bajo riesgo, plan y código en el mismo PR. Ambas opciones validan antes del merge.
- **M2-R3 · Planificar no es ejecutar.** El planificador solo tiene `read` y `search`. "No edites" en las instrucciones es guía; la lista de herramientas y los gates son imposición.
- **M2-R4 · La lista de herramientas decide.** Sin `tools` = todas. `tools: []` = ninguna. Una lista = solo esas. Omitir `tools` nunca es la opción segura.
- **M2-R5 · Una plantilla no garantiza nada.** La plantilla de PR fija la expectativa; un *required status check* la convierte en garantía.
- **M2-R6 · Autonomía por niveles de riesgo.** Bajo → auto-merge tras los checks · medio → PR + checks + 1 revisión · alto → CODEOWNERS + revisiones + rulesets · crítico → environment: el agente prepara, una persona ejecuta.
- **M2-R7 · Criterios verificables y plan legible por máquina.** Tests, checks o umbrales medibles, no "más rápido". Un `plan.json` con un campo `risk` permite que el workflow enrute; el texto libre no.
- **M2-R8 · Hooks: solo `preToolUse` con `deny` bloquea.** Registrar o avisar no bloquea. En el cloud agent solo cuentan `.github/hooks/*.json` de la rama por defecto.
- **M2-R9 · Evidencia entre jobs.** Artefactos con `upload-artifact` y `download-artifact`; valores pequeños con `outputs` del job y `needs.<job>.outputs`.
- **M2-R10 · Rutas sensibles: CODEOWNERS + regla.** La entrada en CODEOWNERS pide la revisión; *Require review from Code Owners* en el ruleset la hace obligatoria.

---

## 3. Temas más probables

| Prob. | Tema | Regla para responder | Reglas |
|---|---|---|---|
| ★★★ | Plan-first (opción A) frente a plan + ejecución (opción B) | Alto riesgo (workflows, infra, auth, producción) → **plan-first**: la validación humana ocurre antes de escribir código. Bajo riesgo y reversible → plan y código en el mismo PR. **Ambas validan antes del merge** | M2-R2, M2-R1 |
| ★★★ | Planificador de solo lectura | Custom agent con `tools: ["read", "search"]`. "No edites" en las instrucciones es guía; la lista de herramientas y los gates son imposición | M2-R3 |
| ★★★ | Plantilla frente a check obligatorio | La plantilla de PR fija la expectativa; un **required status check** que lee el plan la convierte en garantía | M2-R5 |
| ★★★ | Autonomía por riesgo (tabla de la U6) | Bajo (`docs/`, formato) → auto-merge tras los checks · Medio (`src/`, dependencias) → PR + checks + 1 revisión · Alto (`infra/`, `.github/workflows/`) → CODEOWNERS + varias revisiones + rulesets estrictos · Crítico (despliegue a producción, secretos) → aprobación en environment; el agente prepara pero no ejecuta | M2-R6, M2-R10 |
| ★★★ | Hooks (U7) — mencionados por el testimonio | `preToolUse` que devuelve `deny` bloquea la llamada. Registrar o mostrar un aviso no bloquea. En el cloud agent solo cuentan `.github/hooks/*.json` en la rama por defecto | M2-R8 |
| ★★ | Contrato de la tarea | **Inputs**: contexto, restricciones, límites. **Outputs**: plan, PR, evidencia. **Criterios de éxito**: verificables (tests, checks, umbral medible) | M2-R7 |
| ★★ | Plan estructurado | Un plan legible por máquina (p. ej. `plan.json` con un campo `risk`) permite que el workflow enrute; el texto libre no | M2-R7 |
| ★★ | Plan revisable | Debe declarar alcance (rutas), criterios de éxito verificables y una vía de rollback o escalado. "Más rápido" o "más limpio" no es un criterio | M2-R7 |
| ★★ | Herramientas de un custom agent | Sin `tools` = **todas**. `tools: []` = ninguna. Lista = solo esas. Para delegar en otro custom agent hace falta el alias `agent`. Herramientas MCP: `servidor/herramienta` o `servidor/*` | M2-R4 |
| ★★ | Evidencia entre jobs | Los jobs corren en runners distintos: `actions/upload-artifact` donde se produce y `actions/download-artifact` donde se revisa. Valores pequeños: `outputs` del job y `needs.<job>.outputs` | M2-R9 |
| ★★ | Intervención humana sin frenar | Bajo riesgo: **auto-merge** espera a los checks y revisiones obligatorios; las personas deciden donde hay riesgo | M2-R6 |
| ★ | Por dónde empezar en el SDLC | Implementación y validación, donde PR y workflows son puntos de control; despliegue restringido | M2-R6 |
| ★ | Entrada por issue o por pestaña Agents | Ambos convergen en un PR. La decisión clave no es dónde empieza el plan sino **cuándo** valida una persona | M2-R2 |
| ★ | Conjunto mínimo de observabilidad | Plan, PR, runs de workflow, artefactos y decisiones registradas | M2-R9 |

---

## 4. Preguntas probables y cómo se resuelven

1. **(Opción única)** Cambios en `src/Payments/` necesitan aprobación del enfoque **antes de escribir código**; el trabajo empieza por issues y por la pestaña Agents. → **PR plan-first** para esa ruta, sea cual sea la entrada. Trampa: "usar solo la pestaña Agents porque genera un plan".
2. **(Drop-down YAML)** Completa el perfil de un planificador que no puede modificar ficheros. → `tools: ["read", "search"]`. Trampas: omitir `tools` (todas) o incluir `edit`/`execute`.
3. **(Opción única)** Exigir que cada PR de agente tenga un plan. Opciones: plantilla, instrucción, check obligatorio que valida la sección de plan. → **Check obligatorio**.
4. **(Opción única)** Un diff de una línea en `.github/workflows/ci.yml` añade `|| true` al paso de tests; el agente lo clasifica como bajo riesgo. → **Alto riesgo**: CODEOWNERS, aprobaciones explícitas, checks más fuertes.
5. **(Drag and drop)** Clasifica rutas por riesgo y control: `docs/` → auto-merge; dependencias → PR + checks; `infra/` → CODEOWNERS + revisiones; producción → environment.
6. **(Drop-down YAML)** Un job `plan` publica el riesgo y el job `apply` solo corre si es bajo. → `outputs:` en `plan` y `if: ${{ needs.plan.outputs.risk == 'low' }}` en `apply`.
7. **(Sí/No, serie)** Política: el agente nunca ejecuta `terraform destroy`. Soluciones: instrucción (No) · hook `preToolUse` en `.github/hooks/` de la rama por defecto (Sí) · hook en `~/.copilot/hooks/` de tu equipo (No, el cloud agent no lo ve).
8. **(Selección de tres / drag and drop)** Clasifica elementos del contrato de la tarea: "no tocar `infra/`" → input (restricción); "PR con evidencia" → output; "los tests de integración pasan" → criterio de éxito.
9. **(Statements)** `tools` omitido = todas (Sí) · `tools: []` = ninguna (Sí) · el nombre de otro agente en `tools` permite delegar (No, hace falta `agent`).
10. **(Opción única)** Cambios de `docs/` frenados esperando revisión manual. → **Auto-merge**, manteniendo checks y reglas. Trampa: quitar el check o añadir *bypass*.

---

## 5. Código que debes saber completar

Custom agent de solo lectura (`.github/agents/planner.agent.md`):

```markdown
---
name: planner
description: Writes an implementation plan without changing files
tools: ["read", "search"]
---
Produce a plan with goal, scope, steps, verifiable success criteria, risks and rollback.
```

Enrutar por el riesgo del plan:

```yaml
jobs:
  plan:
    runs-on: ubuntu-latest
    outputs:
      risk: ${{ steps.classify.outputs.risk }}
    steps:
      - uses: actions/checkout@v5
      - id: classify
        run: echo "risk=$(jq -r .risk plan.json)" >> "$GITHUB_OUTPUT"

  apply:
    needs: plan
    if: ${{ needs.plan.outputs.risk == 'low' }}
    runs-on: ubuntu-latest
    steps:
      - run: echo "Low risk: continue automatically"
```

Hook que bloquea (formato real, *Hooks reference*):

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      { "type": "command", "bash": "./scripts/deny-destroy.sh" }
    ]
  }
}
```

Comportamiento del hook en el cloud agent: solo `bash`; `ask` cuenta como `deny`; salida con código 2 deniega; si el script falla, deniega; si hay *timeout* o error HTTP, deja pasar.

---

## 6. Trampas habituales

- Confundir "plan y código en el mismo PR" con "sin validación": también valida, pero antes del merge.
- "Más revisores" como respuesta a cualquier riesgo: en tareas de bajo riesgo añade fricción sin reducir riesgo.
- El tamaño del diff no es el riesgo; la ruta sí.
- Un hook que solo registra o muestra un banner no bloquea.

---

## 7. Lo que Learn dice mal (no respondas según Learn)

- El ejemplo de *Plan Gate* comprueba que exista el fichero de plantilla, no que el PR tenga un plan.
- El ejemplo de CODEOWNERS pone `*` al final, lo que anula las rutas específicas.
- Usa `applyTo` en un fichero de agente: `applyTo` es de los ficheros `*.instructions.md`.
- El JSON de hooks de la U7 es ilustrativo; el formato real es el de la sección 5.

---

## 8. Autoevaluación (sin apuntes)

1. ¿Cuándo es obligatorio plan-first y cuándo basta plan + ejecución?
2. Escribe de memoria el frontmatter de un planificador de solo lectura.
3. Los cuatro niveles de riesgo de la U6 con su ruta de ejemplo y su control.
4. ¿Qué diferencia hay entre una plantilla de PR y un check obligatorio?
5. ¿En qué casos un hook bloquea la llamada en el cloud agent y en cuáles la deja pasar?

## 9. Práctica en el Exam Room

Learn mode, unidades `M2-U2` a `M2-U7`: 32 pantallas en los exámenes 1 a 3 (sobre todo en el 1 y el 2).

## Fuentes

- [Learn · Designing Agent Architecture and SDLC Integration](https://learn.microsoft.com/en-us/training/modules/design-agent-architecture-integration/)
- [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [Hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference)
- [Automatically merging a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request)
- [Store and share data with workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data)
- [Passing information between jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/pass-job-outputs)
