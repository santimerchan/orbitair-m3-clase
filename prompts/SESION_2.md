# Sesión 2 · Prompts para el asistente de código

Antes de empezar: `uv run python starter/resolver_hasta.py 1`. Las reglas generales están en `AGENTS.md`.

## Ejercicio 1 · Migrar el loop a un grafo

```text
Sesión 2, Ejercicio 1. En starter/orbitair/grafo.py completa solo ruta_agente() y construir_grafo(), siguiendo los
docstrings y usando los nodos que ya están resueltos. No completes abrir_checkpointer ni nodo_aprobacion.
No abras src/. Al final corre `uv run starter/c2/01_migrar_a_langgraph.py` y confirma si la trayectoria es la
misma que en la sesión 1 (13/13).
```

Plan B: `uv run python herramientas/plan_b.py 2 1`

## Ejercicio 2 · Checkpoints

```text
Sesión 2, Ejercicio 2. En starter/orbitair/grafo.py completa solo abrir_checkpointer(), siguiendo su docstring.
No abras src/. Al final corre en este orden: `uv run starter/c2/02_checkpoints.py`, luego con `--turno 1` y luego
con `--turno 2`. Explícame qué sobrevivió entre los dos últimos procesos.
```

Plan B: `uv run python herramientas/plan_b.py 2 2`

## Ejercicio 3 · Human-in-the-loop

```text
Sesión 2, Ejercicio 3. En starter/orbitair/grafo.py completa solo nodo_aprobacion(), siguiendo los 3 pasos del
docstring. Nada con efectos puede ejecutarse antes de interrupt().
No abras src/. Al final corre en este orden: `uv run starter/c2/03_human_in_the_loop.py`, luego con `--pausar` y
luego con `--reanudar editar --monto 150`.
```

Plan B: `uv run python herramientas/plan_b.py 2 3`

## Ejercicio 4 · Streaming de estados (no hay código por completar)

```text
Sesión 2, Ejercicio 4. No edites nada. Corre `uv run starter/c2/04_streaming.py`, luego con `--modo values` y
luego con `--id A-11 --fallas`. Compara en una tabla qué emite cada modo y cuándo usar cada uno.
```

## Ejercicio 5 · Debugging del grafo (diagnóstico)

```text
Sesión 2, Ejercicio 5. No edites nada. Corre `uv run starter/c2/05_debug_grafo.py`. Con las aristas y la historia
del estado, dime la causa del GraphRecursionError y por qué subir recursion_limit no lo arregla. Cita las líneas
de salida que lo demuestran.
```
