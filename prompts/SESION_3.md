# Sesión 3 · Multiagente

Dos terminales en la raíz del repo. Preparación (una vez):

```bash
uv run python herramientas/preparar.py 3
```

**Terminal 1** (asistente): `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`  
**Terminal 2**: aquí corres los scripts.

## Ejercicio 1 · Workers

En Claude Code escribe `/s3e1` (o pega este texto en tu asistente):

```text
Sesión 3, Ejercicio 1. En starter/orbitair/workers.py completa solo AgenteWorker.ejecutar() y config_worker(), siguiendo los docstrings. El filtro por documento se aplica antes del top-k y los errores pasan por el triage.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c3/01_workers.py
```

Opcional:

- `uv run starter/c3/01_workers.py --dominio equipaje --pregunta "¿Dónde está mi valija OA-582331?"`

Plan B: `uv run python herramientas/plan_b.py 3 1`

## Ejercicio 2 · Routing por intención

En Claude Code escribe `/s3e2` (o pega este texto en tu asistente):

```text
Sesión 3, Ejercicio 2. En starter/orbitair/orquestador.py completa solo validar_ruteo() y rutear(), siguiendo los docstrings. La salida del router es estructurada y forzada con tool_choice. No completes el ejercicio 3.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c3/02_routing.py
```

Opcional:

- `uv run starter/c3/02_routing.py --id M-17`

Plan B: `uv run python herramientas/plan_b.py 3 2`

## Ejercicio 3 · Orquestador y paralelismo

En Claude Code escribe `/s3e3` (o pega este texto en tu asistente):

```text
Sesión 3, Ejercicio 3. En starter/orbitair/orquestador.py completa solo asignar_workers() y construir_orquestador(), siguiendo los docstrings: un Send por intención y sin llamar al LLM si la consulta está fuera de alcance.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c3/03_orquestador.py
```

Opcional:

- `uv run starter/c3/03_orquestador.py --id M-17`
- `uv run starter/c3/03_orquestador.py --todas`
- `uv run starter/c3/03_orquestador.py --mermaid`

Plan B: `uv run python herramientas/plan_b.py 3 3`

## Ejercicio 4 · ¿Se justifica el grafo?

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c3/04_se_justifica.py
```

Opcional:

- `uv run starter/c3/04_se_justifica.py --cruces 0.02`

## Ejercicio 5 · Human-in-the-loop multiagente

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c3/05_hitl_multiagente.py
```

Opcional:

- `uv run starter/c3/05_hitl_multiagente.py --decision rechazar`
