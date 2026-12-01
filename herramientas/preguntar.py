"""Hace una o varias preguntas al agente de starter/ y muestra qué hizo y qué respondió.

    uv run python herramientas/preguntar.py "¿Cómo viene el vuelo OA1203 de hoy a Lima?"
    uv run python herramientas/preguntar.py "¿Dónde está mi valija OA-582331?" "¿Y el vuelo OA0218?"
    uv run python herramientas/preguntar.py --pasajero P-1002 "¿Dónde está mi valija OA-771045?"

Con más de una pregunta, son turnos de la misma conversación (el agente recuerda los anteriores).
Corre el código que tengas en starter/orbitair/: sirve para comprobar cada ejercicio con tus propias preguntas.
En modo mock el "modelo" reconoce códigos de vuelo (OA1203), de valija (OA-582331) y de reserva (H2LQ7Z).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "starter"))
sys.stdout.reconfigure(encoding="utf-8")

from orbitair.agente import Agente  # noqa: E402
from orbitair.llm import MOCK, MODELO  # noqa: E402
from orbitair.memoria import Sesion  # noqa: E402
from orbitair.operaciones import pasajero, reiniciar_db  # noqa: E402
from orbitair.pricing import fmt_usd  # noqa: E402
from orbitair.trayectoria import imprimir_traza  # noqa: E402


def main() -> None:
    args = sys.argv[1:]
    pid = "P-1001"
    if "--pasajero" in args:
        i = args.index("--pasajero")
        pid = args[i + 1]
        del args[i:i + 2]
    if not args or args[0].startswith("--"):
        sys.exit(__doc__)
    reiniciar_db()
    sesion = Sesion(Agente(pid, pasajero(pid)["nombre"]))
    print(f"Agente {MODELO}{' (MOCK)' if MOCK else ''} · pasajero {pid}\n")
    for n, texto in enumerate(args, 1):
        print(f"━━ Pregunta {n}: {texto}")
        r = sesion.preguntar(texto)
        imprimir_traza(r)
        print(f"\n   herramientas: {r.herramientas or '—'} · parada: {r.parada} · {len(r.pasos)} pasos · "
              f"{r.tokens} tokens · {fmt_usd(r.costo_usd)}\n")


if __name__ == "__main__":
    main()
