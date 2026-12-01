# GH-600 · Guía de examen · M5 · Memory, State, and Evaluation

**Dominios:** D3 · Memory, state and execution · 10–15 % (unidades 2–4) y D4 · Evaluation, error analysis and tuning · 15–20 % (unidades 5–6). En conjunto, **13–18 preguntas** de 52: es el módulo con más peso.
**Unidades:** U2 Estrategias de memoria · U3 Estado y deriva de contexto · U4 Continuidad entre herramientas · U5 Señales de evaluación y *quality gates* · U6 Fallos del agente y mejora del comportamiento.

Método y escala de probabilidad: ver [índice](GH600-GUIA-EXAMEN-00-INDICE.md).

---

## 1. Qué busca el examen aquí

- **D3:** que el estado viva en artefactos duraderos de GitHub (issue, PR, commits, runs, artefactos) y no en el chat; que sepas qué guardar, cuánto tiempo y cuándo reiniciar. Copilot Memory aparece en el testimonio.
- **D4:** que evalúes con **señales del sistema**, que leas un log y clasifiques la causa, y que corrijas en la capa correcta. El testimonio menciona diagnóstico desde logs e historial de sesión.

Viñetas del study guide: memoria a corto, largo plazo y externa · acotar la memoria a la tarea · caducidad, poda y reinicio · registrar progreso y decisiones · reanudar sin repetir · detectar y corregir la deriva · evitar contexto en conflicto u obsoleto · compartir estado · resultados esperados y restricciones · señales cualitativas y cuantitativas · escaneo automático · alinear criterios con la intención · identificar fallos en logs, planes, trazas y artefactos · clasificar la causa raíz · refinar instrucciones, workflows, memoria y herramientas.

---

## 2. Temas más probables · D3 (U2–U4)

| Prob. | Tema | Regla para responder |
|---|---|---|
| ★★★ | Copilot Memory (testimonio) | Dos tipos: **hechos de repositorio** (pertenecen a un solo repositorio, los crean usuarios con escritura, no se agregan entre los repositorios de la organización ni se copian a un fork) y **preferencias de usuario** (te siguen entre repositorios). Antes de usar un hecho, Copilot comprueba sus citas contra la rama actual: es un juicio, no una garantía |
| ★★★ | Memoria frente a instrucciones | Una regla que debe llegar al agente **en cada sesión** va en las instrucciones del repositorio, no en Copilot Memory |
| ★★★ | Caducidad y borrado | 90 días sin refuerzo (hechos de repositorio configurables entre 7 y 180). Se reinicia cuando Copilot hace *upvote*, **no** al recuperarla. Para que no se use: **borrarla** (los hechos, en los ajustes del repositorio, con permiso de escritura). Desactivar el uso de memoria no borra nada; desaparecer de la lista no es estar borrada |
| ★★ | Tipos de memoria | Corto plazo = la sesión · largo plazo = curada y reutilizada · externa = artefactos de GitHub, la **fuente de verdad** |
| ★★ | Qué guardar | Requisitos, decisiones y enfoque de validación. No pasos intermedios ni duplicados |
| ★★ | Mantenimiento | Caducidad (tiempo) · poda (lo inútil o enorme) · resumen (historia larga pero válida) · reinicio (requisitos o supuestos que cambiaron) |
| ★★ | El PR como ancla de estado | Plan y decisiones en la descripción, actualizada cuando cambian, con enlaces a commits y runs. Nada crítico solo en el chat |
| ★★ | Deriva de contexto | Se detecta si el PR no cumple los criterios, si los commits contradicen decisiones o si faltan o fallan checks. Se corrige volviendo a la fuente de verdad (issue y PR) |
| ★★ | Resultados de checks obsoletos | **Require branches to be up to date before merging**. Un re-run usa el mismo SHA y la misma ref que el run original |
| ★★ | Continuidad entre herramientas | Referencias duraderas, no contexto copiado. Copilot CLI: `/delegate` (o `&`) pasa la tarea al cloud agent con un *checkpoint* en rama nueva y PR borrador; apunta a la rama actual salvo `--base` |
| ★★ | Retención de artefactos | 90 días por defecto; 1–90 en repos públicos, 1–400 en privados; `retention-days` no puede superar el límite del repositorio; un artefacto borrado no se recupera |

## 3. Temas más probables · D4 (U5–U6)

| Prob. | Tema | Regla para responder |
|---|---|---|
| ★★★ | Clasificar la causa raíz (testimonio: logs) | **Razonamiento**: tenía la información y las herramientas y decidió mal · **Mal uso de herramienta** · **Contexto o entorno**: información en conflicto u obsoleta, SDK ausente, permiso que falta |
| ★★★ | Corregir en la capa correcta | Razonamiento → instrucciones (p. ej. los comandos correctos de build y test) · contexto → memoria y estado (una fuente de verdad) · entorno o herramienta → configuración (`copilot-setup-steps.yml`, `tools`, permisos). **Nunca** debilitar el check |
| ★★★ | Check saltado frente a ausente | Job saltado por `if` = *Success*, no bloquea. Workflow saltado por filtro de rama o ruta = *Pending*, **bloquea** |
| ★★★ | Señales de evaluación | Status checks y runs, feedback de revisión, señales de seguridad. **Nunca** la confianza del agente. CI en verde no prueba que se hizo lo que se pidió: comparar criterios de aceptación con commits y resultados |
| ★★ | `Resource not accessible by integration` | Falta un permiso del token: añadir el *scope* concreto al job concreto |
| ★★ | *Quality gates* de seguridad | **Require code scanning results** (regla de ruleset con umbral de severidad) · `dependency-review-action` con `fail-on-severity` · herramienta de terceros → `upload-sarif` con `sarif_file` · CodeQL: `security-events: write` + `init` y `analyze` |
| ★★ | Checks obligatorios mapeados a objetivos | Build y tests → calidad · escaneos → riesgo · checks de política → cambios de workflows e infra |
| ★★ | Tareas ambiguas | Sin criterios precisos no hay ejecución autónoma: primero resultado esperado, restricciones, rutas y validación |
| ★★ | Ajustar herramientas | Sin `tools` = todas; refinar con una lista que encaje con la tarea |
| ★ | Trazabilidad del ajuste | Cambios de comportamiento del agente en un PR acotado que enlaza los runs y commits que los motivan |
| ★ | Aprobación de PR de Copilot | Quien pidió el PR a Copilot no puede aprobarlo; hace falta otra persona |

---

## 4. Preguntas probables y cómo se resuelven

1. **(Opción única)** Copilot Memory guarda "formatea con `dotnet format`", pero la regla debe aplicarse en **cada** sesión. → Instrucciones del repositorio.
2. **(Opción única)** Un hecho de repositorio está desactualizado. → Borrarlo en los ajustes del repositorio. Trampas: esperar a que caduque, desactivar la memoria personal.
3. **(Statements)** Recuperar un hecho reinicia su caducidad (No) · un hecho de Repo1 se usa en Repo2 (No) · tu preferencia te sigue a otro repo (Sí).
4. **(Drag and drop)** Caducidad, poda, resumen o reinicio para: informes de test de pocos días · artefacto de 2 GB subido por error · PR con docenas de runs · requisitos cambiados.
5. **(Opción única, log)** `error NETSDK1045: The current .NET SDK does not support targeting .NET 9.0`. → Entorno: instalar el SDK en `copilot-setup-steps.yml`.
6. **(Opción única)** El agente repite `dotnet test` sin `--configuration Release` y falla. → Escribir los comandos correctos en las instrucciones del repositorio. Trampa: relajar el check.
7. **(Opción única)** Check obligatorio en *Pending* en un PR que solo cambia `docs/`. → El workflow tiene un filtro `paths` y no se ejecuta, así que el check queda pendiente. Quitar el filtro del workflow y saltar el job con un `if` (un job saltado informa *Success*).
8. **(Drop-down YAML)** Subir resultados SARIF de un escáner de terceros. → `security-events: write`, `github/codeql-action/upload-sarif`, `sarif_file`.
9. **(Drop-down YAML)** El informe de tests se sube también cuando fallan y se guarda 30 días. → `if: ${{ always() }}` y `retention-days: 30`.
10. **(Opción única)** Un desarrollador empezó en Copilot CLI, rechazó un enfoque y el cloud agent lo implementó después. → Plan y decisiones en la descripción del PR, actualizada.
11. **(Opción única)** Dos PR pasaron checks contra un `main` antiguo y el merge rompió `main`. → **Require branches to be up to date before merging**. Trampa: re-run (mismo SHA).
12. **(Opción única)** Los PR del agente cumplen CI pero ignoran un criterio de aceptación del issue. → Error de razonamiento: comparar intención con resultados; aclarar criterios.

---

## 5. Código que debes saber completar

Evidencia en cada run, con vida definida:

```yaml
- name: Run tests
  run: dotnet test --logger trx --results-directory reports

- name: Upload test report
  if: ${{ always() }}
  uses: actions/upload-artifact@v4
  with:
    name: test-report
    path: reports/
    retention-days: 30
```

SARIF de una herramienta de terceros:

```yaml
jobs:
  scan:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@v5
      - run: ./tools/scanner --format sarif --output results.sarif
      - uses: github/codeql-action/upload-sarif@v4
        with:
          sarif_file: results.sarif
```

Revisión de dependencias como barrera:

```yaml
- uses: actions/dependency-review-action@v4
  with:
    fail-on-severity: high
```

---

## 6. Trampas habituales

- Guardar "todo" en memoria: duplicados y pasos intermedios se convierten en contexto en conflicto.
- Un re-run no prueba contra la base más reciente.
- `success()` es la condición por defecto: sin `always()`, el informe no se sube justo cuando fallan los tests.
- "Aumentar la retención a 400 días" como respuesta a un problema de almacenamiento.
- Clasificar como fallo de herramienta un error de decisión con información y herramientas correctas.
- Mostrar alertas en el PR no es lo mismo que bloquear el merge.

---

## 7. Lo que Learn dice mal o no dice

- Learn no da cifras de Copilot Memory. Algunas guías de la comunidad repiten **28 días** de caducidad: Docs dice **90**.
- Learn trata la memoria de forma genérica; las preguntas de Copilot Memory se responden con Docs.

---

## 8. Autoevaluación (sin apuntes)

1. ¿Qué diferencia hay entre un hecho de repositorio y una preferencia de usuario, y dónde se borra cada uno?
2. ¿Qué reinicia la caducidad de una memoria y qué no?
3. Clasifica: SDK ausente · el agente usa `bash` para editar ficheros cuando tiene la herramienta de edición · el agente ignora un criterio del issue.
4. ¿Por qué un check obligatorio puede quedarse en *Pending* para siempre?
5. Escribe el paso que sube SARIF de terceros.
6. Tres formas de convertir resultados de seguridad en una barrera de merge.

## 9. Práctica en el Exam Room

Learn mode, unidades `M5-U2` a `M5-U6`: 42 pantallas en los exámenes 1 a 3 (el módulo con más práctica disponible).

## Fuentes

- [Learn · Memory, State, and Evaluation](https://learn.microsoft.com/en-us/training/modules/memory-state-evaluation/)
- [About Copilot Memory](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory) · [Manage Copilot Memory for yourself](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself)
- [Delegate tasks to Copilot cloud agent (CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/delegate-tasks-to-cca)
- [Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks) · [Control jobs with conditions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions) · [Re-run workflows and jobs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)
- [Store and share data with workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data) · [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
- [Upload a SARIF file](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/integrate-with-existing-tools/upload-sarif-file) · [Set code scanning merge protection](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/set-merge-protection) · [Customize the dependency review action](https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/customize-dependency-review-action)
- [Expressions](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions)
- [Customize the agent environment](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)
