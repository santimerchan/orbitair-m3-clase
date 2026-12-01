# Sesión 5 · Prompts para el asistente de código

Antes de empezar: `uv sync` y `uv run python starter/resolver_hasta.py 4`. Las reglas generales están en `AGENTS.md`.
Los ejercicios 1 a 4 van en orden: el 3 usa las trazas que deja el 2, y `--gate` necesita la corrida completa del 4.

## Ejercicio 1 · Instrumentar y leer una traza

```text
Sesión 5, Ejercicio 1. Completa solo Observacion.registrar_llm y Observacion.registrar_tool en
starter/orbitair/trazas.py, y atender() en starter/orbitair/evals.py, siguiendo docstrings y comentarios TODO.
No completes las demás funciones de evals.py. No abras src/. Al final corre `uv run starter/c5/01_trazas.py`.
```

Plan B: `uv run python herramientas/plan_b.py 5 1`

## Ejercicio 2 · Sesiones y costo por sesión

```text
Sesión 5, Ejercicio 2. En starter/orbitair/evals.py completa solo resumen_sesiones(), siguiendo su docstring.
No abras src/. Al final corre `uv run starter/c5/02_sesiones.py` y dime cuál es la sesión más cara y por qué.
```

Plan B: `uv run python herramientas/plan_b.py 5 2`

## Ejercicio 3 · Evals de trayectoria

```text
Sesión 5, Ejercicio 3. En starter/orbitair/evals.py completa solo trayectoria_de_traza() y evaluar_trayectoria(),
siguiendo docstrings y comentarios TODO: todo se lee de la traza, no del resultado en memoria.
No abras src/. Al final corre `uv run starter/c5/03_evals.py` (necesita las trazas del ejercicio 2).
```

Plan B: `uv run python herramientas/plan_b.py 5 3`

## Ejercicio 4 · Datasets, experimentos y gate de regresión

```text
Sesión 5, Ejercicio 4. En starter/orbitair/evals.py completa solo chequear_regresion(), siguiendo docstring y
comentarios TODO.
No abras src/. Al final corre `uv run starter/c5/04_experimentos.py` y después
`uv run starter/c5/04_experimentos.py --gate v1-serie`. Ese último comando debe terminar con código 1 porque el
gate no pasa: es lo esperado, no lo corrijas.
```

Plan B: `uv run python herramientas/plan_b.py 5 4`

## Ejercicio 5 · Diagnóstico con trazas (análisis)

```text
Sesión 5, Ejercicio 5. No edites nada. Corre `uv run starter/c5/05_diagnostico.py`. Baja de las métricas a los
casos y de un caso a su traza, y señala la causa de la regresión en una traza concreta.
```
