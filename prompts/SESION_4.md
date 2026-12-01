# Sesión 4 · MCP

Dos terminales en la raíz del repo. Preparación (una vez):

```bash
uv run python herramientas/preparar.py 4
```

**Terminal 1** (asistente): `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`  
**Terminal 2**: aquí corres los scripts.

## Ejercicio 1 · Construir el server

En Claude Code escribe `/s4e1` (o pega este texto en tu asistente):

```text
Sesión 4, Ejercicio 1. En starter/orbitair/mcp_server.py completa solo registrar_consultar_vuelo, registrar_politicas y registrar_prompts, siguiendo los docstrings (SDK mcp 2.x: no uses FastMCP).
No completes herramientas_permitidas ni ejecutar_auditado (ejercicio 3) ni nada de mcp_cliente.py (ejercicio 2). Es normal que iniciar_reembolso aparezca en una sesión de solo consulta: se corrige en el ejercicio 3.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c4/01_server.py
```

Opcional:

- `uv run starter/c4/01_server.py --schema`

Plan B: `uv run python herramientas/plan_b.py 4 1`

## Ejercicio 2 · El agente como cliente

En Claude Code escribe `/s4e2` (o pega este texto en tu asistente):

```text
Sesión 4, Ejercicio 2. En starter/orbitair/mcp_cliente.py completa solo spec_openai() y ClienteMCP.llamar(), siguiendo los docstrings: cada etiqueta de error del server se traduce a la excepción que corresponde.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c4/02_cliente.py
```

> La parte B todavía aborta todo: es lo esperado hasta completar el ejercicio 3.

Plan B: `uv run python herramientas/plan_b.py 4 2`

## Ejercicio 3 · Seguridad y permisos

Antes de completar (terminal 2):

```bash
uv run starter/c4/03_seguridad.py
```

En Claude Code escribe `/s4e3` (o pega este texto en tu asistente):

```text
Sesión 4, Ejercicio 3. En starter/orbitair/mcp_server.py completa solo herramientas_permitidas() y ejecutar_auditado(), siguiendo los docstrings y los comentarios TODO: un rol desconocido no ve ninguna herramienta, cada llamada queda auditada y ningún error interno sale del server.
Antes de editar, di en máximo 3 líneas qué vas a hacer. No ejecutes comandos: yo verifico en otra terminal.
No abras src/. Al terminar, resume en máximo 3 líneas qué cambiaste.
```

Verifica (terminal 2):

```bash
uv run starter/c4/03_seguridad.py
uv run starter/c4/02_cliente.py --parte B
```

Plan B: `uv run python herramientas/plan_b.py 4 3`

## Ejercicio 4 · Reembolsos sobre MCP

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c4/04_orquestador_mcp.py
```

## Ejercicio 5 · Servers de terceros

No hay código por completar: se corre y se discute.

Verifica (terminal 2):

```bash
uv run starter/c4/05_terceros.py
```
