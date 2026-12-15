# GH-600 · Guía de examen · M4 · Multi-Agent systems and orchestration

**Dominio:** D5 · Multi-agent coordination · 15–20 % → **8–10 preguntas** de 52.
**Unidades:** U2 Responsabilidades de cada agente · U3 Orquestación con workflows · U4 Aislamiento, permisos y concurrencia · U5 Conflictos y arbitraje · U6 Observabilidad y evidencia · U7 Fallos a escala y recuperación. El ciclo de vida de los agentes (añadir, actualizar, retirar) se apoya también en M6 U7.

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

Que coordines varios agentes **con los mecanismos de GitHub** (eventos, ramas, PR, checks, artefactos) y no con un orquestador oculto. Las preguntas suelen darte un síntoma (runs que se cancelan, PR que se bloquean, nadie sabe qué agente hizo qué) y piden el diseño que lo evita.

Viñetas del study guide: patrón de orquestación · aislamiento para ejecución paralela · detectar y resolver conflictos · artefactos para revisión y auditoría · documentar decisiones y *handoffs* · identificar ejecuciones fallidas, parciales o atascadas · patrones de recuperación (rollback y *human-in-the-loop*) · análisis posterior · responder a degradación · añadir, actualizar o sustituir y retirar agentes.

---

## 2. Reglas clave para el examen

Las reglas que más deciden respuestas en este módulo. Su código aparece en la columna *Reglas* de los temas más probables y en el [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

- **M4-R1 · Un agente, una rama, un PR y un workflow.** Cada agente con su rama, su PR y su workflow o job con permisos mínimos. Compartir rama o contexto produce commits intercalados y propiedad ambigua.
- **M4-R2 · Paralelo solo con rutas aisladas.** Si dos agentes pueden tocar los mismos ficheros, en secuencia.
- **M4-R3 · Ámbitos estrechos y aplicables.** Dependencias → manifiestos y lockfiles · refactorización → `src/` sin manifiestos, lockfiles ni workflows · seguridad → valida e informa.
- **M4-R4 · La orquestación se ve en GitHub.** Eventos de Actions y artefactos, no scripts externos. `workflow_run` se dispara en cada finalización: comprueba `conclusion == 'success'`. `needs: [a, b]` para fan-in.
- **M4-R5 · `cancel-in-progress` cancela, no serializa.** Con `true`, el run en curso se cancela. Sin él, el nuevo espera y solo queda uno pendiente.
- **M4-R6 · Conflictos: arbitraje con GitHub.** PR, checks obligatorios y CODEOWNERS. Conflictos semánticos → check obligatorio sobre el resultado combinado con `main`. Duplicados → deciden los propietarios, nunca el primer merge.
- **M4-R7 · Dos fallos, parar y escalar.** Mismo check obligatorio fallado dos veces o conflicto tras dos rebases → parar. El informe dice qué chocó, qué se intentó y qué opciones hay.
- **M4-R8 · Modos de fallo.** Parcial = PR sin evidencia · atascado = checks que fallan o aprobaciones que no llegan · en conflicto = PR que se bloquean · *flapping* = reruns sin converger.
- **M4-R9 · Atribución y traspasos visibles.** Prefijo en el título, etiqueta y rama por agente. Secciones Plan, Evidence y Decisions. Resumen del traspaso commiteado.
- **M4-R10 · Los artefactos son la evidencia principal.** Para el análisis posterior. Un artefacto que desaparece → audit log de la organización con `action:artifact.destroy`.
- **M4-R11 · Ciclo de vida sin perder rastro.** Añadir con rol, rutas y workflow propios. Actualizar sin romper los PR abiertos. Retirar con un PR revisado, conservando el historial.

---

## 3. Temas más probables

| Prob. | Tema | Regla para responder | Reglas |
|---|---|---|---|
| ★★★ | Aislamiento por agente | Una rama (`agent/<rol>/<ticket>`), un PR y un workflow con permisos mínimos por agente. Compartir rama o contexto produce commits intercalados, propiedad ambigua y *thrash* | M4-R1 |
| ★★★ | Orquestación secuencial con `workflow_run` | Se dispara en **cada** finalización: hay que comprobar `github.event.workflow_run.conclusion == 'success'` | M4-R4 |
| ★★★ | Paralelo solo sobre rutas aisladas | Si dos agentes pueden tocar los mismos ficheros, el paralelismo aumenta la inestabilidad, no el rendimiento | M4-R2 |
| ★★★ | Ámbito de cada agente | Dependencias → manifiestos y lockfiles · Refactorización → `src/`, nunca manifiestos, lockfiles ni workflows · Seguridad → valida e informa; cambia código solo si la tarea es explícitamente un arreglo de seguridad | M4-R3 |
| ★★ | Orquestación oculta | Coordinar fuera de GitHub (script en una VM, llamadas directas entre agentes) no deja evidencia. Expresarla con eventos de Actions y artefactos compartidos | M4-R4 |
| ★★ | Coordinación mediante artefactos | Agente restringido → artefacto estructurado → paso controlado que escribe | M4-R4 |
| ★★ | Concurrencia | `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`; nombres únicos entre workflows. `cancel-in-progress: true` **cancela** el run en curso; sin él, el nuevo espera (solo uno pendiente) | M4-R5 |
| ★★ | Conflictos | Arbitraje con PR, checks y CODEOWNERS. Arreglos incompatibles → parar y escalar con qué chocó, qué se intentó y las opciones | M4-R6, M4-R7 |
| ★★ | Modos de fallo | Ejecución parcial (PR sin evidencia) · flujo atascado (checks que fallan una y otra vez o aprobaciones que no llegan) · salidas en conflicto (PR que se bloquean) · *flapping* (reruns sin converger) | M4-R8 |
| ★★ | Recuperación | Reintentos acotados; **si el mismo check obligatorio falla dos veces, parar y escalar** con enlaces y resumen; PR pequeños para que el rollback sea seguro | M4-R7 |
| ★★ | Evidencia para el análisis posterior | Línea de tiempo del PR = qué cambió y cuándo · resultados de checks = qué falló y cuántas veces · historial de runs = patrones de fallos y cancelaciones · artefactos = por qué | M4-R10 |
| ★★ | Atribución | Título `[agent: dependency] …` y etiqueta `agent: dependency`; secciones del PR: Plan, Evidence, Decisions and handoffs | M4-R9 |
| ★★ | Ciclo de vida del agente | Añadir: rol, rutas, prefijo de rama y workflow propios. Actualizar: las tareas nuevas usan la versión nueva del perfil y los PR abiertos conservan la que los creó. Retirar: PR revisado, conservar historial, reasignar el trabajo abierto | M4-R11 |
| ★ | Sesión atascada del cloud agent | `gh agent-task view N --log --follow` (en *public preview*, `gh` ≥ 2.80) | M4-R10 |
| ★ | Fan-in | Un job con `needs: [a, b]` espera a ambos | M4-R4 |

---

## 4. Preguntas probables y cómo se resuelven

1. **(Opción única, con tabla de runs)** Dos agentes empujan a la misma rama y los runs se alternan entre *Failure* y *Canceled*. → **Rama y PR propios por agente**. Trampa: grupo de concurrencia (limpia el historial pero no separa a los agentes).
2. **(Drop-down YAML)** El workflow de revisión debe ejecutarse solo cuando termina **con éxito** el del agente de dependencias. → `on: workflow_run` con `types: [completed]` e `if: ${{ github.event.workflow_run.conclusion == 'success' }}`.
3. **(Drag and drop)** Asigna tareas a agentes: lockfile → dependencias; extraer una clase en `src/` → refactorización; informe de resultados de escaneo → seguridad.
4. **(Opción única)** Un script en una VM encadena agentes con una carpeta compartida; nadie puede diagnosticar fallos. → Workflows de Actions disparados por eventos y artefactos.
5. **(Selección de dos)** ¿Qué fuentes muestran con qué frecuencia falló un check y si se cancelaron runs? → **Resultados de checks** e **historial de runs**. Trampa: la línea de tiempo del PR.
6. **(Opción única)** El agente lleva ocho intentos con el mismo error en `build`. → Parar al segundo fallo del mismo check y escalar con enlaces y resumen. Trampas: `continue-on-error`, más reintentos.
7. **(Statements)** PR sin runs ni artefactos = ejecución parcial (Sí) · dos PR que se bloquean = salidas en conflicto (Sí) · una aprobación que no llega en tres días = *flapping* (No, atascado).
8. **(Opción única)** Un cambio coordinado de tres agentes llegó en un solo PR y revertirlo quita también un arreglo de seguridad. → PR pequeños y acotados por agente.
9. **(Opción única)** Actualizas el perfil de un custom agent con PR abiertos. → Los PR abiertos siguen con la versión que los creó; las tareas nuevas usan la nueva.
10. **(Drop-down CLI)** Crear el PR del agente con atribución y rama propia. → `gh pr create --head "agent/dependency/${ISSUE}" --title "[agent: dependency] …" --label "agent: dependency"`.

---

## 5. Código que debes saber completar

Secuencia gobernada por el resultado del paso anterior:

```yaml
on:
  workflow_run:
    workflows: ["Dependency agent"]
    types: [completed]

jobs:
  review:
    if: ${{ github.event.workflow_run.conclusion == 'success' }}
    runs-on: ubuntu-latest
    steps:
      - run: echo "Dependency agent finished successfully"
```

Concurrencia por workflow y rama:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

Fan-in:

```yaml
jobs:
  security-review:
    needs: [dependency-agent, refactor-agent]
    runs-on: ubuntu-latest
    steps:
      - run: echo "Both agents finished"
```

Seguir una sesión del cloud agent:

```bash
gh agent-task view 42 --log --follow
```

---

## 6. Trampas habituales

- `cancel-in-progress: true` no "serializa": cancela el run en curso.
- `types: [completed]` incluye los runs fallidos.
- Pedir más reintentos o más tests cuando el problema es de diseño (rama compartida, PR combinado).
- La línea de tiempo del PR no cuenta fallos.
- Borrar el perfil de un agente directamente pierde el rastro de auditoría.

---

## 7. Lo que Learn dice mal (no respondas según Learn)

- U4: dice que la `concurrency` a nivel de job solo actúa dentro de un run; según Docs, también serializa entre runs.
- U4: la tabla dice que el modo local no admite sesiones en paralelo; no está verificado en Docs, así que no cuentes con esa pregunta.
- U7: encadena subagentes con `agents` y `handoffs` en el frontmatter; `handoffs` es de VS Code y el cloud agent lo ignora. En GitHub, delegar requiere el alias de herramienta `agent`.
- U7: dice que el agente no puede firmar commits y propone añadirlo al *bypass*; según Docs, los commits del cloud agent van firmados, y un actor en *bypass* se salta todas las reglas.

---

## 8. Autoevaluación (sin apuntes)

1. ¿Por qué falla un diseño en el que dos agentes comparten rama, aunque no haya conflictos de merge?
2. Escribe el `if` que filtra un `workflow_run` exitoso.
3. Los cuatro modos de fallo y una señal de cada uno.
4. ¿Cuándo se escala en lugar de reintentar?
5. ¿Qué versión de un custom agent usa un PR que ya estaba abierto cuando se actualizó el perfil?

## 9. Práctica en el Exam Room

Learn mode, unidades `M4-U2` a `M4-U7`: 30 pantallas en los exámenes 1 a 3. Añade `M6-U7` para el ciclo de vida.

## Fuentes

- [Learn · Multi-Agent systems and orchestration](https://learn.microsoft.com/en-us/training/modules/multi-agent-systems-orchestration/)
- [Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- [Control workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
- [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [Use cloud agent from the CLI](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-from-cli)
- [Responsible use: agents](https://docs.github.com/en/copilot/responsible-use/agents)
- [gh pr create](https://cli.github.com/manual/gh_pr_create)
