# OrbitAir · M3 — Agentes y Orquestación

**AI Engineering 2.0 · Módulo 3 · Repo de las clases en vivo**

OrbitAir es una aerolínea regional ficticia de LATAM. En el M1 su sistema aprendió a clasificar consultas de
pasajeros; en el M2, a responderlas con sus políticas oficiales (RAG). En el M3 aprende a **actuar**: un agente
que consulta los sistemas de OrbitAir (vuelos, valijas, reservas), combina el dato con la política y, cuando hace
falta, inicia un trámite, con una persona aprobando lo que tiene efectos. Se construye sesión a sesión:
loop a mano → LangGraph → multiagente → MCP → trazabilidad y evals.

Trabajamos como se trabaja hoy: con un **asistente de código agéntico** (Cursor o Claude Code). Tú especificas,
revisas el cambio y lo verificas con un script.

## Empezar (5 minutos)

Necesitas [`git`](https://git-scm.com/), [`uv`](https://docs.astral.sh/uv/) y Cursor o Claude Code.

```bash
git clone https://github.com/santimerchan/orbitair-m3-clase.git
cd orbitair-m3-clase
git switch clase-1
uv sync                      # crea .venv e instala las dependencias
cp .env.example .env         # trae ORBITAIR_MOCK=1: no necesitas API key
uv run src/c1/02_loop_react.py --id A-01     # prueba: debe decir "Trayectoria correcta en 1/1"
```

La primera corrida descarga un tokenizador, así que necesita internet.

**Modo mock** (`ORBITAIR_MOCK=1`): el "modelo" es un guion determinista. Sirve para ver cada mecanismo con
resultados reproducibles y sin costo; no sirve para juzgar la calidad del agente. Para usar un modelo real, pon tu
`OPENAI_API_KEY` en `.env` y `ORBITAIR_MOCK=0`. **Nunca subas tu `.env`.**

## Cómo seguir cada sesión

1. `git switch clase-N`
2. `uv sync` y, desde la sesión 2, `uv run python starter/resolver_hasta.py N-1` (deja resueltas las anteriores).
3. Abre `prompts/SESION_N.md`, pega el prompt del ejercicio en tu asistente, revisa el plan y el diff.
4. Corre el script del ejercicio. Si el script no lo demuestra, no está terminado.
5. Al final: `git add starter && git commit -m "Sesión N"`.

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
| `prompts/` | Un prompt por ejercicio para tu asistente (los de código, probados con Claude Code). |
| `AGENTS.md`, `CLAUDE.md` | Las reglas que sigue el asistente en este repo. |
| `starter/` | **Donde trabajas.** Las funciones clave están vacías (`TODO` + `NotImplementedError`). |
| `src/` | Solución de referencia. Mírala **después** de intentarlo. |
| `herramientas/plan_b.py` | Resuelve un ejercicio puntual en `starter/`. |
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
