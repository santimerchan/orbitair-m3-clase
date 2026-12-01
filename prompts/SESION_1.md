# Sesión 1 · Prompts para el asistente de código

Copia el bloque completo en el chat del agente (Cursor o Claude Code), con el repo abierto. Las reglas generales
están en `AGENTS.md`. Si algo no funciona, usa el plan B que aparece al final de cada ejercicio.

## Ejercicio 1 · Una vuelta, desarmada

```text
Sesión 1, Ejercicio 1. En starter/orbitair/tools.py completa solo spec_consultar_vuelo() y ejecutar_tool(),
siguiendo sus docstrings.

Para spec_consultar_vuelo usa _spec, como las otras especificaciones del archivo, con exactamente estos textos:
- descripción: "Estado actual de un vuelo de OrbitAir: estado (programado, demorado, cancelado, en vuelo, aterrizado), horario programado y estimado, minutos de demora y causa. Usarla siempre que el pasajero pregunte por un vuelo concreto, antes de responder sobre demoras, cancelaciones o derechos que dependan del vuelo."
- codigo_vuelo (string, requerido): "Código del vuelo: 'OA' + 4 dígitos, ej. OA1203."
- fecha (string, opcional): "Fecha del vuelo AAAA-MM-DD. Omitir si el pasajero no la dice."

En ejecutar_tool: el pasajero sale siempre de ctx, nunca de los argumentos que propone el modelo.
No abras src/ ni toques otras funciones. Al final corre `uv run starter/c1/01_una_tool.py` y explícame qué pasa en el "punto de control".
```

Plan B: `uv run python herramientas/plan_b.py 1 1`

## Ejercicio 2 · El loop ReAct

```text
Sesión 1, Ejercicio 2. En starter/orbitair/agente.py completa solo Agente.correr(), siguiendo los 5 pasos del
docstring. Importante: toda tool_call recibe su mensaje de herramienta, aunque haya fallado.
No completes ReglasDeParada.evaluar ni el triage de errores: son los ejercicios 3 y 4.
No abras src/. Al final corre `uv run starter/c1/02_loop_react.py`. Lo esperado en este punto es 12/13
trayectorias correctas: A-09 falla hasta el ejercicio 4 y no hay que corregirlo ahora.
```

Plan B: `uv run python herramientas/plan_b.py 1 2`

## Ejercicio 3 · Colgar el loop y salvarlo

Corre **primero** `uv run starter/c1/03_colgar_el_loop.py` para ver el loop colgado. Después:

```text
Sesión 1, Ejercicio 3. En starter/orbitair/agente.py completa solo ReglasDeParada.evaluar(), con las reglas en
este orden: max_pasos, llamada repetida, presupuesto y tiempo. No cambies los límites por defecto ni los prompts.
No abras src/. Al final corre `uv run starter/c1/03_colgar_el_loop.py` y muéstrame una tabla con parada, pasos,
tokens y USD de las 4 configuraciones.
```

Plan B: `uv run python herramientas/plan_b.py 1 3`

## Ejercicio 4 · Triage de errores

```text
Sesión 1, Ejercicio 4. En starter/orbitair/errores.py completa solo clasificar_error() y ejecutar_con_triage(),
siguiendo los docstrings. Lo desconocido se aborta (fail closed) y al modelo no le llegan detalles de un error
que aborta.
No abras src/. Al final corre `uv run starter/c1/04_errores.py` y resume qué decidió el triage en E1 a E5.
```

Plan B: `uv run python herramientas/plan_b.py 1 4`

## Ejercicio 5 · Memoria de corto y largo plazo

```text
Sesión 1, Ejercicio 5. En starter/orbitair/memoria.py completa solo recortar_historial() y extraer_hechos(),
siguiendo los docstrings: se descartan turnos completos y solo se guardan observaciones sin error.
No abras src/. Al final corre `uv run starter/c1/05_memoria.py` y explícame por qué falla el recorte ingenuo.
```

Plan B: `uv run python herramientas/plan_b.py 1 5`
