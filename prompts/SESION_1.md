# Sesión 1 · Anatomía de un agente

Dos terminales en la raíz del repo. Preparación (una vez):

```bash
uv run python herramientas/preparar.py 1
```

**Terminal 1** (asistente): `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`  
**Terminal 2**: aquí corres los scripts.

## Ejercicio 1 · Una vuelta, desarmada

En Claude Code escribe `/s1e1` (o pega este texto en tu asistente):

```text
Sesión 1, Ejercicio 1. En starter/orbitair/tools.py completa solo spec_consultar_vuelo() y ejecutar_tool(), siguiendo sus docstrings.

Para spec_consultar_vuelo usa _spec, como las otras especificaciones del archivo, con exactamente estos textos:
- descripción: "Estado actual de un vuelo de OrbitAir: estado (programado, demorado, cancelado, en vuelo, aterrizado), horario programado y estimado, minutos de demora y causa. Usarla siempre que el pasajero pregunte por un vuelo concreto, antes de responder sobre demoras, cancelaciones o derechos que dependan del vuelo."
- codigo_vuelo (string, requerido): "Código del vuelo: 'OA' + 4 dígitos, ej. OA1203."
- fecha (string, opcional): "Fecha del vuelo AAAA-MM-DD. Omitir si el pasajero no la dice."

En ejecutar_tool el pasajero sale siempre de ctx, nunca de los argumentos que propone el modelo. No toques otras funciones.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c1/01_una_tool.py
```

Opcional:

- `uv run starter/c1/01_una_tool.py --id A-02 --crudo`

Plan B: `uv run python herramientas/plan_b.py 1 1`

## Ejercicio 2 · El loop ReAct

En Claude Code escribe `/s1e2` (o pega este texto en tu asistente):

```text
Sesión 1, Ejercicio 2. En starter/orbitair/agente.py completa solo Agente.correr(), siguiendo los 5 pasos del docstring. Toda tool_call recibe su mensaje de herramienta, aunque haya fallado.
No completes ReglasDeParada.evaluar ni el triage (ejercicios 3 y 4). Lo esperado en este punto es 12/13 trayectorias: A-09 falla hasta el ejercicio 4 y no hay que corregirlo.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c1/02_loop_react.py
```

Opcional:

- `uv run starter/c1/02_loop_react.py --id A-02`

Plan B: `uv run python herramientas/plan_b.py 1 2`

## Ejercicio 3 · Colgar el loop y salvarlo

Antes de completar (terminal 2):

```bash
uv run starter/c1/03_colgar_el_loop.py
```

En Claude Code escribe `/s1e3` (o pega este texto en tu asistente):

```text
Sesión 1, Ejercicio 3. En starter/orbitair/agente.py completa solo ReglasDeParada.evaluar(), con las reglas en este orden: max_pasos, llamada repetida, presupuesto y tiempo. No cambies los límites por defecto ni los prompts.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c1/03_colgar_el_loop.py
```

Opcional:

- `uv run starter/c1/03_colgar_el_loop.py --traza`

Plan B: `uv run python herramientas/plan_b.py 1 3`

## Ejercicio 4 · Triage de errores

En Claude Code escribe `/s1e4` (o pega este texto en tu asistente):

```text
Sesión 1, Ejercicio 4. En starter/orbitair/errores.py completa solo clasificar_error() y ejecutar_con_triage(), siguiendo los docstrings. Lo desconocido se aborta (fail closed) y al modelo no le llegan detalles de un error que aborta.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c1/04_errores.py
uv run starter/c1/04_errores.py --sin-triage
```

Opcional:

- `uv run starter/c1/02_loop_react.py`

Plan B: `uv run python herramientas/plan_b.py 1 4`

## Ejercicio 5 · Memoria

En Claude Code escribe `/s1e5` (o pega este texto en tu asistente):

```text
Sesión 1, Ejercicio 5. En starter/orbitair/memoria.py completa solo recortar_historial() y extraer_hechos(), siguiendo los docstrings: se descartan turnos completos y solo se guardan observaciones sin error.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c1/05_memoria.py
```

Plan B: `uv run python herramientas/plan_b.py 1 5`
