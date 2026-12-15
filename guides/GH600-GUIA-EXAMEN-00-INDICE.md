# GH-600 · Guía práctica para aprobar · Índice y método

Seis guías, una por módulo de Microsoft Learn, orientadas a una sola cosa: **qué es más probable que te pregunten y cómo se responde**. Complementan a `GH600-STUDY-GUIDE.md` (qué leer) y al Exam Room (practicar).

Actualizado: 1 de diciembre de 2026. Hechos de producto comprobados en el código fuente de GitHub Docs del 30 de noviembre de 2026.

| Guía | Módulo de Learn | Dominio del examen | Preguntas esperadas (de 52) |
|---|---|---|---|
| [M1](GH600-GUIA-EXAMEN-M1.md) | Foundations of Agentic AI in GitHub | Transversal (vocabulario de D1, D2 y D6) | Sin peso propio; aparece dentro de otras |
| [M2](GH600-GUIA-EXAMEN-M2.md) | Designing Agent Architecture and SDLC Integration | D1 · 15–20 % | 8–10 |
| [M3](GH600-GUIA-EXAMEN-M3.md) | Tooling, MCP, and Agent Execution Environments | D2 · 20–25 % | 10–13 |
| [M4](GH600-GUIA-EXAMEN-M4.md) | Multi-Agent systems and orchestration | D5 · 15–20 % | 8–10 |
| [M5](GH600-GUIA-EXAMEN-M5.md) | Memory, State, and Evaluation | D3 · 10–15 % y D4 · 15–20 % | 13–18 |
| [M6](GH600-GUIA-EXAMEN-M6.md) | Governance, guardrails, and operations | D6 · 10–15 % | 5–8 |

Las cifras salen de aplicar los pesos del study guide a 52 preguntas. Es una estimación, no un reparto publicado.

---

## 1. Cómo se ha inferido la probabilidad

Nadie fuera de Microsoft conoce el banco de preguntas. Lo que sigue es una **inferencia** a partir de cinco señales, de más a menos fuerte:

1. **Testimonio de primera mano** (una sola fuente: el blog de Sameera Man, agosto de 2026). Es la única persona que ha publicado detalles concretos tras aprobar.
2. **Viñeta del study guide**: el contrato de lo que se puede preguntar.
3. **Énfasis en Learn**: *Decision guidance*, *Important*, *Key takeaway*, tablas y listas numeradas, e ideas que se repiten en varios módulos.
4. **Código en la unidad**: YAML, JSON o CLI, que es la materia prima de las preguntas *drop-down* y *code completion*.
5. **Precisión en GitHub Docs**: los temas con una respuesta inequívoca (un nombre de ajuste, un valor por defecto, un comportamiento documentado) son los más fáciles de convertir en pregunta.

Escala usada en todas las guías:

| Marca | Significado |
|---|---|
| ★★★ Muy probable | Testimonio + viñeta del study guide, o viñeta + énfasis fuerte en Learn + código o Docs precisos |
| ★★ Probable | Viñeta del study guide + énfasis o repetición en Learn |
| ★ Posible | Una sola señal |

Las demás guías y webs de preparación que aparecen en las búsquedas (Readynez, mscertquiz, letslearngenai, gauravkhurana.com, agenticlately en dev.to) **no son de personas que hayan hecho el examen**. Repiten el study guide y los pesos. Los "practice tests" que prometen preguntas reales son *dumps*: no los uses.

---

## 2. Lo que se sabe del formato

| Dato | Fuente | Fiabilidad |
|---|---|---|
| 120 minutos, 700/1000 para aprobar, en inglés | Study guide y página de la certificación | Oficial |
| Tipos posibles: opción única y múltiple, *build list*, *drag and drop*, *hot area* / *drop-down*, caso práctico | Microsoft, *Exam duration and exam experience* | Oficial (genérico para todos los exámenes) |
| Las series problema-solución ("Does this meet the goal?") no se pueden revisar | Microsoft, *Understanding questions that you can't review* | Oficial |
| **52 preguntas, un caso práctico de 10** | Sameera Man | Primera mano, una fuente |
| Opción múltiple, *drag and drop*, *drop-downs* y **completar código** | Sameera Man | Primera mano |
| "Not a theory exam": YAML de workflows, bloques `permissions`, alcance del `GITHUB_TOKEN`, `id-token: write`, hooks, logs e historial de sesión, Copilot Memory, restricción de herramientas MCP | Sameera Man | Primera mano |
| El blog habla de 140 minutos | Sameera Man | Probablemente tiempo total en el asiento (con acuerdo y encuesta); la duración del examen publicada es 120 min |

Consecuencia práctica: **un tercio o más de las preguntas te enseñará YAML, JSON, un comando o un log**. Si no lees YAML con soltura, ese es tu primer riesgo.

---

## 3. Los 15 temas más probables de todo el examen

Si solo tienes dos horas, repasa esto. Cada tema enlaza a la guía donde se desarrolla, y la columna *Reglas* da el código de las reglas clave que aplican (sección 2 de cada guía de módulo).

| # | Tema | Regla que tienes que aplicar | Guía | Reglas |
|---|---|---|---|---|
| 1 | Bloque `permissions` del `GITHUB_TOKEN` | Por defecto de solo lectura en el workflow; escritura solo en el job que escribe. Si declaras un permiso, los no declarados pasan a `none` | M3, M6 | M3-R1, M6-R1 |
| 2 | Lo que puede el agente = token + credenciales | `permissions` solo limita el `GITHUB_TOKEN`; un PAT en el job conserva todo su acceso | M1, M3 | M1-R2, M3-R2 |
| 3 | Guía frente a imposición | Instrucciones, plantillas y comentarios orientan; rulesets, checks obligatorios, revisiones obligatorias, environments y hooks `preToolUse` que deniegan imponen | M1, M2, M6 | M1-R1 |
| 4 | Hooks | `preToolUse` + `deny` bloquea; en el cloud agent solo vale `.github/hooks/*.json` de la rama por defecto | M2, M6 | M2-R8, M6-R6 |
| 5 | MCP en el cloud agent | JSON con `tools` obligatorio (lista blanca; `*` = todas); secretos con prefijo `COPILOT_MCP_` en el entorno de Copilot | M3 | M3-R4 |
| 6 | Registro MCP frente a lista blanca | *MCP Registry URL* + **Allow all** = catálogo sin bloquear; **Registry only** = imponer (bloquea *connectors*). No se aplica al cloud agent | M3 | M3-R5 |
| 7 | `GITHUB_TOKEN` y nuevos runs | Lo que hace el `GITHUB_TOKEN` no dispara workflows, salvo `workflow_dispatch` y `repository_dispatch`. Novedad en GitHub.com: un PR creado o actualizado con él genera runs que esperan **Approve workflows to run** | M3 | M3-R3 |
| 8 | Plan-first frente a plan + ejecución | Alto riesgo (workflows, infra, auth, producción) → plan-first: validación humana antes de escribir código | M2 | M2-R2 |
| 9 | Planificador de solo lectura | Custom agent con `tools: ["read", "search"]`; sin `tools` = todas las herramientas | M2 | M2-R3, M2-R4 |
| 10 | Niveles de riesgo | `.github/workflows/`, `infra/`, `security/` = alto por defecto, aunque el diff sea de una línea; producción y secretos = crítico → environment | M2, M6 | M2-R1, M6-R2 |
| 11 | Copilot Memory | Hecho de repositorio frente a preferencia de usuario; caduca a los 90 días sin refuerzo; una regla que debe aplicarse siempre va en instrucciones | M5 | M5-R2, M5-R3 |
| 12 | Diagnóstico desde logs | Clasificar: razonamiento, mal uso de herramienta, contexto o entorno; cada causa se corrige en una capa distinta | M5 | M5-R9 |
| 13 | Check saltado frente a ausente | Job saltado por `if` = Success; workflow saltado por filtro de ruta = Pending y bloquea | M5 | M5-R10 |
| 14 | Aislamiento multiagente | Una rama, un PR y un workflow con permisos mínimos por agente; en paralelo solo sobre rutas aisladas | M4 | M4-R1, M4-R2 |
| 15 | Aprobación humana donde reduce riesgo | Merge, despliegue y acceso a secretos; nada de aprobar pasos rutinarios. **Prevent self-review** en el environment | M6 | M6-R3, M6-R4 |

---

## 4. Técnica para el día del examen

- **Lee primero la última frase.** "You need to…" fija el requisito; "least privilege", "must not", "without slowing delivery" eliminan atajos.
- **Fíjate en el objeto de "ensure".** "Ensure the agent *cannot*…" pide imposición; "ensure the rule *is provided to the agent*" pide un mecanismo de contexto (instrucciones), no un bloqueo.
- **Descarta la guía disfrazada de control.** Si una opción es "añadir una instrucción" y el enunciado pide garantizar, casi seguro es incorrecta.
- **Descarta el atajo que afloja un control**: `write-all`, añadir al agente a la lista de *bypass*, `continue-on-error: true`, desactivar el firewall, `pull_request_target`.
- **Una solución parcial es incorrecta.** Si cumple la mitad del requisito, es un distractor.
- **Caso práctico:** lee primero la pregunta y después solo la parte del caso que necesitas (consejo del testimonio). Reserva unos 20 minutos para él.
- **Series problema-solución:** no puedes volver. Evalúa cada solución por separado contra el requisito completo.
- **Ritmo:** 52 preguntas en 120 minutos son unos 2 minutos por pregunta. Marca y sigue; vuelve al final.
- No tendrás acceso a Microsoft Learn durante el examen.

---

## 5. Cómo practicar con el Exam Room

- **Learn mode → filtra por unidad** (por ejemplo `M3-U3`) en los exámenes 1, 2 y 3 para estudiar las lecciones del módulo y pulsa *Test me on this*.
- **Practice mode** con un examen completo, y al terminar **Practise again → Mistakes**.
- **Exam mode** para medir. Objetivo antes de presentarte: **≥ 850 de forma estable** en preguntas que no hayas visto.
- Pantallas por módulo en los tres exámenes: M1 17, M2 32, M3 32, M4 30, M5 47, M6 32.
- **Drill 1** (10 preguntas, 25 minutos): las páginas de GitHub Docs que el study guide enlaza como documentación y que los tres exámenes no cubrían: agentes de organización, custom agents del Copilot SDK, el perfil *implementation planner* y la guía de guardrails de Copilot en la nube.
- El examen 3 tiene 70 pantallas: las 52 con el formato del examen real (incluido el caso práctico) y, detrás, 18 de refuerzo sobre detalles de GitHub Docs. Para ensayar solo el formato real: *Number of questions* 41, sin *Shuffle question order* y 120 minutos.

---

## Fuentes

- [Study guide for Exam GH-600](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600)
- [GitHub Certified: Agentic AI Developer](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-developer/)
- [Exam duration and exam experience](https://learn.microsoft.com/en-us/credentials/support/exam-duration-exam-experience)
- [Understanding questions that you can't review](https://learn.microsoft.com/en-us/credentials/certifications/posts/understanding-questions-that-you-cannot-review)
- [Sameera Man · I Passed the GH-600 Exam — Reflections, Study Tips, and Free Labs](https://sameeraman.github.io/blog/2026/08/09/gh600-exam-reflections/)
- Guías sin experiencia de examen, consultadas y descartadas como fuente de formato: [Readynez](https://www.readynez.com/en/blog/gh-600-exam-guide-how-to-prepare-for-githubs-agentic-ai-developer-certification/), [mscertquiz](https://mscertquiz.com/blog/gh-600-study-guide), [letslearngenai](https://letslearngenai.com/guide/certifications/microsoft/gh-600), [gauravkhurana.com](https://gauravkhurana.com/docs/AI/gh-600-agentic-ai/), [dev.to · vishal3698](https://dev.to/vishal3698/how-im-studying-for-the-gh-600-github-certified-agentic-ai-developer-from-zero-4ppc)
