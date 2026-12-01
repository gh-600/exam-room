# GH-600 · Guía de examen · M1 · Foundations of Agentic AI in GitHub

**Dominio:** transversal. No tiene peso propio, pero su vocabulario sostiene muchas preguntas de D1 (arquitectura), D2 (herramientas) y D6 (gobierno).
**Unidades:** U2 Agentic AI en el SDLC · U3 Plan, Act, Evaluate · U4 GitHub como *system of record* y *control plane* · U5 Riesgos y trazabilidad · U6 *Contributor model*.
**Estimación:** 3–6 preguntas apoyadas en este módulo, repartidas dentro de otros dominios.

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

No te pedirá definiciones. Pondrá este vocabulario dentro de un escenario y te obligará a decidir tres cosas:

1. ¿Esto lo **impone la plataforma** o es solo orientación?
2. ¿La evaluación se basa en **señales del sistema** o en lo que dice el agente?
3. ¿Quién es **responsable** del resultado?

---

## 2. Temas más probables

| Prob. | Tema | Regla para responder |
|---|---|---|
| ★★★ | Imposición frente a guía | Solo bloquea lo que GitHub hace cumplir: rulesets o branch protection, checks obligatorios, revisiones obligatorias, environments, hooks `preToolUse` que deniegan. Instrucciones, plantillas, etiquetas y comentarios **orientan** |
| ★★★ | Lo que puede el agente = lo que pueden su token y sus credenciales | Learn: *"what the agent can do" often reduces to "what the workflow token and tool credentials can do"*. `permissions` solo limita el `GITHUB_TOKEN`; un PAT en el job conserva su acceso |
| ★★★ | Cada control de GitHub hace una cosa, y solo si está activado | CODEOWNERS **enruta** revisiones; bloquea solo con *Require review from Code Owners*. Un check bloquea solo si es *required*. Los environments controlan **jobs**, no merges |
| ★★ | Workflows de los PR de Copilot | Por defecto no se ejecutan: alguien con escritura revisa y pulsa **Approve and run workflows**. Un push nuevo o cerrar y reabrir el PR no los lanza |
| ★★ | Plan → Act → Evaluate visible | Plan inspeccionable, acción acotada (rama + PR), evaluación con señales objetivas. Si falta una: plan opaco, acción arriesgada o resultado imposible de validar |
| ★★ | Señales de evaluación | Workflow runs y status checks; feedback de revisión; señales de seguridad (code scanning, secret scanning, dependencias). **Nunca la confianza del agente** |
| ★★ | Antipatrones y su mitigación | *Planless execution* → sección de plan + revisión antes del merge · *Over-permissioned* → mínimo privilegio, environments · *Hidden reasoning* → plan, enlace a los runs, decisiones en el PR · *Blind trust* → checks + CODEOWNERS + revisiones + aprobaciones por riesgo |
| ★★ | La responsabilidad no se mueve con la ejecución | Responde quien definió la tarea, fijó los permisos, configuró los controles y aprobó el cambio. Nunca "el agente" ni "GitHub" |
| ★ | Agente frente a asistente | Agente: mantiene un objetivo en varios pasos, usa herramientas, crea rama, commits y PR, itera con feedback. Asistente: sugiere y el usuario aplica cada paso |
| ★ | Rastro mínimo de auditoría | Objetivo declarado, plan inspeccionable, *changeset* acotado, evidencia automática, juicio humano, resultado claro |
| ★ | *Contributor model* y rúbrica | Evaluar el trabajo del agente con los estándares del flujo. Rúbrica: Intent, Scope, Evidence, Ownership, Policy, Fallback |

---

## 3. Preguntas probables y cómo se resuelven

1. **(Opción única)** Política: "el agente nunca debe hacer push a `main`". Opciones: una instrucción, `permissions: contents: read` (con un PAT en el job), un ruleset en `main` sin *bypass*. → **Ruleset**. La instrucción orienta; `permissions` no toca el PAT.
2. **(Opción única)** El PR de Copilot cloud agent no muestra checks. → Un usuario con escritura revisa el diff y pulsa **Approve and run workflows**. Trampa: "haz otro push".
3. **(Opción única)** Existe CODEOWNERS para `/infra/`, pero un PR que tocaba `infra/` se fusionó sin revisión del equipo de plataforma. → Activar **Require review from Code Owners** en el ruleset.
4. **(Sí/No)** "Un PR está listo cuando el agente informa de alta confianza." → **No**. Señales del sistema y de los revisores.
5. **(Selección de dos)** PR de agente fusionado sin descripción ni issue enlazado, con commits acotados, checks y dos aprobaciones. ¿Qué falta del rastro mínimo? → **Objetivo declarado y plan inspeccionable**.
6. **(Opción única, caso práctico)** Tras una regresión, alguien dice que "el responsable es el agente". → Responden quienes definieron la tarea, fijaron permisos, configuraron controles y aprobaron.
7. **(Opción única)** El agente escribe un plan en el PR y pasa los checks, pero entrega haciendo push directo a `main`. ¿Qué propiedad falta? → **Acción acotada a los workflows del repositorio**.
8. **(Opción única)** PR de actualización de dependencias que además cambia `appsettings.json` y un workflow; los checks pasan. → Preguntar por qué cambian esos ficheros, comprobar que los checks cubren ese riesgo y que revisan los propietarios. Trampas: "aprobar porque CI pasa" y "rechazar porque lo escribió una IA".

---

## 4. Código que debes reconocer

CODEOWNERS: **gana la última coincidencia**. El patrón general va primero.

```text
# .github/CODEOWNERS
*                    @org/developers
/.github/workflows/  @org/platform-team
/infra/              @org/platform-team
```

Si `*` estuviera al final, se quedaría con todas las rutas y el equipo de plataforma dejaría de ser propietario.

---

## 5. Trampas habituales

- "Añadir un segundo revisor" no corrige un plan ausente: dos personas miran el mismo diff sin explicar.
- "CI ha pasado" no significa que el cambio sea completo ni de bajo riesgo: los checks solo validan lo que están diseñados para detectar.
- El autor del commit (Copilot) no es el responsable del resultado.
- Una plantilla de PR crea una expectativa, no una garantía.

---

## 6. Autoevaluación (sin apuntes)

1. Nombra los seis controles de GitHub de la U4 y qué impone cada uno.
2. ¿Por qué `contents: read` no impide un push si el job recibe un PAT?
3. ¿Qué tres propiedades hacen visible cada fase del ciclo de vida, y qué se degrada cuando falta cada una?
4. Los cuatro antipatrones y su control.
5. ¿Qué hay que hacer para que corran los workflows en un PR de Copilot?

---

## 7. Práctica en el Exam Room

Learn mode, unidades `M1-U2` a `M1-U6`: 17 pantallas en los exámenes 1 a 3 (la mayoría en el examen 3).

## Fuentes

- [Learn · Foundations of Agentic AI in GitHub](https://learn.microsoft.com/en-us/training/modules/foundations-agentic-ai/)
- [Risks and mitigations for Copilot cloud agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)
- [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
