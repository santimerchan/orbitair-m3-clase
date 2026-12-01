# Sesión 5 · Trazabilidad y evals

Dos terminales en la raíz del repo. Preparación (una vez):

```bash
uv run python herramientas/preparar.py 5
```

**Terminal 1** (asistente): `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`  
**Terminal 2**: aquí corres los scripts.

## Ejercicio 1 · Instrumentar y leer una traza

En Claude Code escribe `/s5e1` (o pega este texto en tu asistente):

```text
Sesión 5, Ejercicio 1. Completa solo Observacion.registrar_llm y Observacion.registrar_tool en starter/orbitair/trazas.py, y atender() en starter/orbitair/evals.py, siguiendo docstrings y comentarios TODO. No completes las demás funciones de evals.py.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c5/01_trazas.py
```

Opcional:

- `uv run starter/c5/01_trazas.py --id M-24`
- `uv run starter/c5/01_trazas.py --id M-23`

Plan B: `uv run python herramientas/plan_b.py 5 1`

## Ejercicio 2 · Sesiones y costo por sesión

En Claude Code escribe `/s5e2` (o pega este texto en tu asistente):

```text
Sesión 5, Ejercicio 2. En starter/orbitair/evals.py completa solo resumen_sesiones(), siguiendo su docstring.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c5/02_sesiones.py
```

> Córrelo una sola vez: el ejercicio 3 evalúa estas trazas.

Plan B: `uv run python herramientas/plan_b.py 5 2`

## Ejercicio 3 · Evals de trayectoria

En Claude Code escribe `/s5e3` (o pega este texto en tu asistente):

```text
Sesión 5, Ejercicio 3. En starter/orbitair/evals.py completa solo trayectoria_de_traza() y evaluar_trayectoria(), siguiendo docstrings y comentarios TODO: todo se lee de la traza, no del resultado en memoria.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c5/03_evals.py
```

> Necesita las trazas del ejercicio 2.

Plan B: `uv run python herramientas/plan_b.py 5 3`

## Ejercicio 4 · Experimentos y gate

En Claude Code escribe `/s5e4` (o pega este texto en tu asistente):

```text
Sesión 5, Ejercicio 4. En starter/orbitair/evals.py completa solo chequear_regresion(), siguiendo docstring y comentarios TODO.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c5/04_experimentos.py
uv run starter/c5/04_experimentos.py --gate v1-serie
```

> `--gate` va después de la corrida completa y termina con código 1: es lo esperado.

Plan B: `uv run python herramientas/plan_b.py 5 4`

## Ejercicio 5 · Diagnóstico con trazas

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c5/05_diagnostico.py
```
