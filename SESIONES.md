# M3 · Mapa de las 5 sesiones Hands On

Cada sesión dura **120 min: 30 de recap + 90 de práctica**.

| Sesión | Tema | Rama | Se completa en `starter/orbitair/` | Consignas |
|---|---|---|---|---|
| 1 | Anatomía de un agente · loop engineering | `clase-1` | `tools.py`, `agente.py`, `errores.py`, `memoria.py` | [EJERCICIOS_C1.md](EJERCICIOS_C1.md) |
| 2 | LangGraph | `clase-2` | `grafo.py` | [EJERCICIOS_C2.md](EJERCICIOS_C2.md) |
| 3 | Multiagente | `clase-3` | `workers.py`, `orquestador.py` | [EJERCICIOS_C3.md](EJERCICIOS_C3.md) |
| 4 | MCP (Model Context Protocol) | `clase-4` | `mcp_server.py`, `mcp_cliente.py` | [EJERCICIOS_C4.md](EJERCICIOS_C4.md) |
| 5 | Trazabilidad y evals de agentes | `clase-5` | `trazas.py`, `evals.py` | [EJERCICIOS_C5.md](EJERCICIOS_C5.md) |

## Cómo usar las ramas

`main` queda siempre limpio. Antes de cada sesión:

```bash
git switch clase-N
uv sync
uv run python starter/resolver_hasta.py N-1   # desde la sesión 2; en la 1 no se corre
```

Reemplaza `N` y `N-1` por los números. La primera vez, además: `cp .env.example .env`.
Al terminar, guarda lo hecho en la rama: `git add starter && git commit -m "Sesión N"`.

## Sesión 1 · Anatomía de un agente (`clase-1`)

Se construye a mano, sin framework, el agente que consulta vuelos, valijas, reservas y políticas.

Preparación: `git switch clase-1`

| Ej. | Min | Qué se desarrolla | Completar | Correr |
|---|---|---|---|---|
| 1 | 15 | Una vuelta, desarmada | `tools.py`: `spec_consultar_vuelo`, `ejecutar_tool` | `uv run starter/c1/01_una_tool.py` |
| 2 | 25 | El loop ReAct | `agente.py`: `correr` | `uv run starter/c1/02_loop_react.py` |
| 3 | 20 | Colgar el loop y salvarlo | `agente.py`: `ReglasDeParada.evaluar` | `uv run starter/c1/03_colgar_el_loop.py` |
| 4 | 15 | Triage de errores | `errores.py`: `clasificar_error`, `ejecutar_con_triage` | `uv run starter/c1/04_errores.py` |
| 5 | 15 | Memoria de corto y largo plazo | `memoria.py`: `recortar_historial`, `extraer_hechos` | `uv run starter/c1/05_memoria.py` |

## Sesión 2 · LangGraph (`clase-2`)

El loop de la sesión 1 pasa a un grafo: mismo comportamiento, ahora inspeccionable.

Preparación: `git switch clase-2` y `uv run python starter/resolver_hasta.py 1`

| Ej. | Min | Qué se desarrolla | Completar | Correr |
|---|---|---|---|---|
| 1 | 25 | Migrar el loop a un grafo | `grafo.py`: `ruta_agente`, `construir_grafo` | `uv run starter/c2/01_migrar_a_langgraph.py` |
| 2 | 20 | Checkpoints | `grafo.py`: `abrir_checkpointer` | `uv run starter/c2/02_checkpoints.py` |
| 3 | 20 | Human-in-the-loop | `grafo.py`: `nodo_aprobacion` | `uv run starter/c2/03_human_in_the_loop.py` |
| 4 | 10 | Streaming de estados | Solo correr y leer | `uv run starter/c2/04_streaming.py` |
| 5 | 15 | Debugging del grafo | Diagnosticar | `uv run starter/c2/05_debug_grafo.py` |

## Sesión 3 · Multiagente (`clase-3`)

Un orquestador, tres especialistas en paralelo y una síntesis. Al final: ¿se justificaba?

Preparación: `git switch clase-3` y `uv run python starter/resolver_hasta.py 2`

| Ej. | Min | Qué se desarrolla | Completar | Correr |
|---|---|---|---|---|
| 1 | 20 | Workers | `workers.py`: `AgenteWorker.ejecutar`, `config_worker` | `uv run starter/c3/01_workers.py` |
| 2 | 20 | Routing por intención | `orquestador.py`: `validar_ruteo`, `rutear` | `uv run starter/c3/02_routing.py` |
| 3 | 25 | Orquestador y paralelismo | `orquestador.py`: `asignar_workers`, `construir_orquestador` | `uv run starter/c3/03_orquestador.py` |
| 4 | 15 | ¿Se justifica el grafo? | Comparar arquitecturas | `uv run starter/c3/04_se_justifica.py` |
| 5 | 10 | Human-in-the-loop en el multiagente | Solo correr y leer | `uv run starter/c3/05_hitl_multiagente.py` |

## Sesión 4 · MCP (`clase-4`)

Las herramientas se publican una vez como server MCP, se consumen desde el agente y se aseguran.

Preparación: `git switch clase-4`, `uv sync` y `uv run python starter/resolver_hasta.py 3`

| Ej. | Min | Qué se desarrolla | Completar | Correr |
|---|---|---|---|---|
| 1 | 25 | Construir el server | `mcp_server.py`: `registrar_consultar_vuelo`, `registrar_politicas`, `registrar_prompts` | `uv run starter/c4/01_server.py` |
| 2 | 20 | El agente como cliente | `mcp_cliente.py`: `spec_openai`, `ClienteMCP.llamar` | `uv run starter/c4/02_cliente.py` |
| 3 | 25 | Seguridad y permisos del server | `mcp_server.py`: `herramientas_permitidas`, `ejecutar_auditado` | `uv run starter/c4/03_seguridad.py` |
| 4 | 10 | El worker de reembolsos sobre MCP | Solo correr y leer | `uv run starter/c4/04_orquestador_mcp.py` |
| 5 | 10 | Servers de terceros | Observar el ataque y las defensas | `uv run starter/c4/05_terceros.py` |

## Sesión 5 · Trazabilidad y evals (`clase-5`)

Instrumentación con Langfuse, evals de trayectoria y un gate de regresión.

Preparación: `git switch clase-5`, `uv sync` y `uv run python starter/resolver_hasta.py 4`

| Ej. | Min | Qué se desarrolla | Completar | Correr |
|---|---|---|---|---|
| 1 | 20 | Instrumentar y leer una traza | `trazas.py`: `Observacion.registrar_llm`, `Observacion.registrar_tool` · `evals.py`: `atender` | `uv run starter/c5/01_trazas.py` |
| 2 | 15 | Sesiones y costo por sesión | `evals.py`: `resumen_sesiones` | `uv run starter/c5/02_sesiones.py` |
| 3 | 25 | Evals de trayectoria | `evals.py`: `trayectoria_de_traza`, `evaluar_trayectoria` | `uv run starter/c5/03_evals.py` |
| 4 | 15 | Datasets, experimentos y gate de regresión | `evals.py`: `chequear_regresion` | `uv run starter/c5/04_experimentos.py` |
| 5 | 15 | Diagnóstico con trazas | Encontrar la causa de una regresión | `uv run starter/c5/05_diagnostico.py` |

Las variantes de cada comando (flags como `--id`) están en el `EJERCICIOS_C*.md` de la sesión.
