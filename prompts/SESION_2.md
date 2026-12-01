# Sesión 2 · LangGraph

Dos terminales en la raíz del repo. Preparación (una vez):

```bash
uv run python herramientas/preparar.py 2
```

**Terminal 1** (asistente): `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`  
**Terminal 2**: aquí corres los scripts.

## Ejercicio 1 · Migrar el loop a un grafo

En Claude Code escribe `/s2e1` (o pega este texto en tu asistente):

```text
Sesión 2, Ejercicio 1. En starter/orbitair/grafo.py completa solo ruta_agente() y construir_grafo(), siguiendo los docstrings y usando los nodos que ya están resueltos. No completes abrir_checkpointer ni nodo_aprobacion.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c2/01_migrar_a_langgraph.py
uv run starter/c2/01_migrar_a_langgraph.py --mermaid
```

Opcional:

- `uv run starter/c2/01_migrar_a_langgraph.py --id A-02`

Plan B: `uv run python herramientas/plan_b.py 2 1`

## Ejercicio 2 · Checkpoints

En Claude Code escribe `/s2e2` (o pega este texto en tu asistente):

```text
Sesión 2, Ejercicio 2. En starter/orbitair/grafo.py completa solo abrir_checkpointer(), siguiendo su docstring.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c2/02_checkpoints.py
```

Opcional:

- `uv run starter/c2/02_checkpoints.py --turno 1`
- `uv run starter/c2/02_checkpoints.py --turno 2`

Plan B: `uv run python herramientas/plan_b.py 2 2`

## Ejercicio 3 · Human-in-the-loop

En Claude Code escribe `/s2e3` (o pega este texto en tu asistente):

```text
Sesión 2, Ejercicio 3. En starter/orbitair/grafo.py completa solo nodo_aprobacion(), siguiendo los 3 pasos del docstring. Nada con efectos puede ejecutarse antes de interrupt().
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c2/03_human_in_the_loop.py
```

Opcional:

- `uv run starter/c2/03_human_in_the_loop.py --pausar`
- `uv run starter/c2/03_human_in_the_loop.py --reanudar editar --monto 150`

> `--reanudar` solo funciona después de `--pausar`.

Plan B: `uv run python herramientas/plan_b.py 2 3`

## Ejercicio 4 · Streaming de estados

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c2/04_streaming.py
uv run starter/c2/04_streaming.py --modo values
```

Opcional:

- `uv run starter/c2/04_streaming.py --id A-11 --fallas`

## Ejercicio 5 · Debugging del grafo

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c2/05_debug_grafo.py
```
