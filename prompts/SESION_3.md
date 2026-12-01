# Sesión 3 · Prompts para el asistente de código

Antes de empezar: `uv run python starter/resolver_hasta.py 2`. Las reglas generales están en `AGENTS.md`.

## Ejercicio 1 · Workers

```text
Sesión 3, Ejercicio 1. En starter/orbitair/workers.py completa solo AgenteWorker.ejecutar() y config_worker(),
siguiendo los docstrings. El filtro por documento se aplica antes del top-k y los errores pasan por el triage.
No abras src/. Al final corre `uv run starter/c3/01_workers.py` y dime cuántas consultas de un dominio quedan
resueltas.
```

Plan B: `uv run python herramientas/plan_b.py 3 1`

## Ejercicio 2 · Routing por intención

```text
Sesión 3, Ejercicio 2. En starter/orbitair/orquestador.py completa solo validar_ruteo() y rutear(), siguiendo los
docstrings. La salida del router es estructurada y forzada con tool_choice.
No completes el ejercicio 3. No abras src/. Al final corre `uv run starter/c3/02_routing.py` y luego con
`--id M-17`. Resume exactitud, precisión y recall.
```

Plan B: `uv run python herramientas/plan_b.py 3 2`

## Ejercicio 3 · Orquestador y paralelismo

```text
Sesión 3, Ejercicio 3. En starter/orbitair/orquestador.py completa solo asignar_workers() y
construir_orquestador(), siguiendo los docstrings: un Send por intención y sin llamar al LLM si está fuera de
alcance.
No abras src/. Al final corre `uv run starter/c3/03_orquestador.py --id M-17` y luego `--todas`.
```

Plan B: `uv run python herramientas/plan_b.py 3 3`

## Ejercicio 4 · ¿Se justifica el grafo? (análisis)

```text
Sesión 3, Ejercicio 4. No edites nada. Corre `uv run starter/c3/04_se_justifica.py` y luego con `--cruces 0.02`.
Con esos datos, recomienda una arquitectura y defiéndela con éxito, costo y latencia por tipo de consulta.
```

## Ejercicio 5 · Human-in-the-loop en el multiagente (observación)

```text
Sesión 3, Ejercicio 5. No edites nada. Corre `uv run starter/c3/05_hitl_multiagente.py` y luego con
`--decision rechazar`. Explica dónde se detiene el sistema y qué se repite (y qué no) al reanudar.
```
