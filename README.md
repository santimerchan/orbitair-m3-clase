# OrbitAir · M3 — Agentes y Orquestación

**AI Engineering 2.0 · Módulo 3 · Repo de las clases en vivo**

OrbitAir es una aerolínea regional ficticia de LATAM. En el M1 su sistema aprendió a clasificar consultas de
pasajeros; en el M2, a responderlas con sus políticas oficiales (RAG). En el M3 aprende a **actuar**: un agente
que consulta los sistemas de OrbitAir (vuelos, valijas, reservas), combina el dato con la política y, cuando hace
falta, inicia un trámite, con una persona aprobando lo que tiene efectos. Se construye sesión a sesión:
loop a mano → LangGraph → multiagente → MCP → trazabilidad y evals.

Trabajamos como se trabaja hoy, con un **asistente de código agéntico** en la terminal (Claude Code). Tú
especificas, revisas el cambio y lo verificas corriendo un script.

## Empezar (5 minutos)

Necesitas [`git`](https://git-scm.com/), [`uv`](https://docs.astral.sh/uv/) y
[Claude Code](https://claude.com/claude-code). El editor o IDE es el que prefieras.

```bash
git clone https://github.com/santimerchan/orbitair-m3-clase.git
cd orbitair-m3-clase
uv run python herramientas/preparar.py 1
```

Ese comando instala todo, crea el `.env` en modo mock y hace una prueba. La primera vez necesita internet.

**Modo mock** (`ORBITAIR_MOCK=1`): el "modelo" es un guion determinista. Sirve para ver cada mecanismo con
resultados reproducibles y sin costo; no sirve para juzgar la calidad del agente. Para usar un modelo real, pon tu
`OPENAI_API_KEY` en `.env` y `ORBITAIR_MOCK=0`. **Nunca subas tu `.env`.**

## Cómo seguir cada sesión

Abre **dos terminales** en la raíz del repo.

1. Una vez, al empezar la sesión N: `uv run python herramientas/preparar.py N`
   (guarda tus cambios con `git stash`, cambia de rama y deja resueltas las sesiones anteriores).
2. **Terminal 1:** `claude --setting-sources project,local --strict-mcp-config --permission-mode manual`
   Claude Code en este repo solo lee y edita `starter/`: no ejecuta comandos ni abre `src/`.
3. En cada ejercicio escribe `/sNeE` en la terminal 1 (por ejemplo `/s1e2`), revisa el cambio y apruébalo.
4. **Terminal 2:** corre el script del ejercicio. Si el script no lo demuestra, no está terminado.

Los comandos de cada ejercicio están en `prompts/SESION_N.md`. ¿Usas otro asistente? Pega allí el texto del prompt.

**¿Te quedaste atrás o algo no funciona?** Deja resueltos los ejercicios 1 a E de la sesión N (guarda copia de tu
versión):

```bash
uv run python herramientas/plan_b.py N E
```

El detalle de las cinco sesiones está en **[SESIONES.md](SESIONES.md)**.

## Qué hay en el repo

| Archivo / carpeta | Qué es |
|---|---|
| `SESIONES.md` | Mapa de las 5 sesiones: ejercicios, tiempos, qué se completa y qué se entrega. |
| `EJERCICIOS_C1.md` … `C5.md` | Las consignas: qué hacer, qué se espera ver y qué discutir. |
| `prompts/` | Por sesión: preparación, prompt y comandos de cada ejercicio. |
| `AGENTS.md`, `CLAUDE.md` | Las reglas que sigue el asistente en este repo. |
| `starter/` | **Donde trabajas.** Las funciones clave están vacías (`TODO` + `NotImplementedError`). |
| `src/` | Solución de referencia. Mírala **después** de intentarlo. |
| `herramientas/preparar.py` | Deja el repo listo para una sesión. |
| `herramientas/plan_b.py` | Resuelve un ejercicio puntual en `starter/`. |
| `.claude/commands/` | Los comandos `/sNeE` de Claude Code. |
| `corpus/` | Políticas de OrbitAir (equipaje, tarifas, reembolsos). |
| `data/` | Base de operaciones mock y consultas etiquetadas. |
| `results/` | Salidas que generan los scripts (no se versiona). |

Los comandos de las consignas aparecen como `python ...`; con uv es `uv run ...`.

## Notas

- **C4 (MCP):** el server corre como subproceso por stdio; no necesita puertos ni cuentas.
- **C5 (Langfuse):** es opcional. Con `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` y `LANGFUSE_BASE_URL` en `.env`
  las trazas también se ven en Langfuse; sin ellas todo queda en `results/c5_trazas/`.
- `orbitair/mcp_terceros.py` contiene **a propósito** una descripción de herramienta maliciosa para estudiar
  *tool poisoning* en la sesión 4.
- Alternativa sin uv: `python -m venv .venv`, actívalo y `pip install -r requirements.txt`.
- Los precios de `pricing.json` cambian con frecuencia: verifícalos en las páginas oficiales.

Todos los datos de pasajeros, reservas y vuelos son ficticios.
