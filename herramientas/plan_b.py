"""Plan B: deja resueltos en starter/ los ejercicios 1..E de la sesión N.

    uv run python herramientas/plan_b.py 3 2     # sesión 3: quedan resueltos los ejercicios 1 y 2

Los ejercicios posteriores a E quedan con sus TODOs. Sirve cuando algo no funciona en
vivo o cuando alguien se quedó atrás: reconstruye los archivos de la sesión desde src/
(no depende de lo que haya en starter/, aunque tenga errores de sintaxis) y guarda
antes una copia de tu versión en results/respaldo_plan_b/.

Las sesiones anteriores se resuelven con starter/resolver_hasta.py.
"""
import ast
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]

# sesión → ejercicio → [(archivo en orbitair/, función)]. Los ejercicios sin código no aparecen.
EJERCICIOS = {
    1: {1: [("tools.py", "spec_consultar_vuelo"), ("tools.py", "ejecutar_tool")],
        2: [("agente.py", "Agente.correr")],
        3: [("agente.py", "ReglasDeParada.evaluar")],
        4: [("errores.py", "clasificar_error"), ("errores.py", "ejecutar_con_triage")],
        5: [("memoria.py", "recortar_historial"), ("memoria.py", "extraer_hechos")]},
    2: {1: [("grafo.py", "ruta_agente"), ("grafo.py", "construir_grafo")],
        2: [("grafo.py", "abrir_checkpointer")],
        3: [("grafo.py", "nodo_aprobacion")]},
    3: {1: [("workers.py", "AgenteWorker.ejecutar"), ("workers.py", "config_worker")],
        2: [("orquestador.py", "validar_ruteo"), ("orquestador.py", "rutear")],
        3: [("orquestador.py", "asignar_workers"), ("orquestador.py", "construir_orquestador")]},
    4: {1: [("mcp_server.py", "registrar_consultar_vuelo"), ("mcp_server.py", "registrar_politicas"),
            ("mcp_server.py", "registrar_prompts")],
        2: [("mcp_cliente.py", "spec_openai"), ("mcp_cliente.py", "ClienteMCP.llamar")],
        3: [("mcp_server.py", "herramientas_permitidas"), ("mcp_server.py", "ejecutar_auditado")]},
    5: {1: [("trazas.py", "Observacion.registrar_llm"), ("trazas.py", "Observacion.registrar_tool"),
            ("evals.py", "atender")],
        2: [("evals.py", "resumen_sesiones")],
        3: [("evals.py", "trayectoria_de_traza"), ("evals.py", "evaluar_trayectoria")],
        4: [("evals.py", "chequear_regresion")]},
}


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True,
                          encoding="utf-8").stdout


def esqueleto(ruta: str) -> str:
    """La versión de la primera vez que el archivo entró al repo: el starter sin completar."""
    primero = git("log", "--diff-filter=A", "--format=%H", "--", ruta).split()[-1]
    return git("show", f"{primero}:{ruta}")


def tramo(fuente: str, nombre: str) -> tuple[int, int]:
    """Líneas [inicio, fin) que ocupa una función o método ('Clase.metodo'), con decoradores."""
    nodo = ast.parse(fuente)
    for parte in nombre.split("."):
        nodo = next(h for h in nodo.body
                    if isinstance(h, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and h.name == parte)
    return min([nodo.lineno] + [d.lineno for d in nodo.decorator_list]) - 1, nodo.end_lineno


def armar(sesion: int, hasta: int, archivo: str) -> str:
    """La solución de src/, devolviendo a esqueleto las funciones de ejercicios posteriores."""
    texto = (ROOT / "src" / "orbitair" / archivo).read_text(encoding="utf-8")
    base = None
    for ejercicio, funciones in EJERCICIOS[sesion].items():
        if ejercicio <= hasta:
            continue
        for destino, nombre in funciones:
            if destino != archivo:
                continue
            base = base or esqueleto(f"starter/orbitair/{archivo}")
            lineas, originales = texto.splitlines(True), base.splitlines(True)
            a, b = tramo(texto, nombre)
            c, d = tramo(base, nombre)
            texto = "".join(lineas[:a] + originales[c:d] + lineas[b:])
    return texto


def main() -> None:
    try:
        sesion, hasta = int(sys.argv[1]), int(sys.argv[2])
        assert sesion in EJERCICIOS and 1 <= hasta <= 5
    except (IndexError, ValueError, AssertionError):
        sys.exit("Uso: uv run python herramientas/plan_b.py SESION EJERCICIO   (sesión 1-5, ejercicio 1-5)")

    archivos = sorted({a for e, fs in EJERCICIOS[sesion].items() if e <= hasta for a, _ in fs})
    respaldo = ROOT / "results" / "respaldo_plan_b" / time.strftime("%Y%m%d-%H%M%S")
    respaldo.mkdir(parents=True, exist_ok=True)
    for archivo in archivos:
        destino = ROOT / "starter" / "orbitair" / archivo
        nuevo = armar(sesion, hasta, archivo)
        shutil.copy(destino, respaldo / archivo)
        destino.write_text(nuevo, encoding="utf-8")
        print(f"  ✓ starter/orbitair/{archivo}")
    sin_codigo = [e for e in range(1, hasta + 1) if e not in EJERCICIOS[sesion]]
    print(f"Sesión {sesion}: resueltos los ejercicios 1..{hasta}."
          + (f" (Sin código por completar: {', '.join(map(str, sin_codigo))}.)" if sin_codigo else ""))
    print(f"Tu versión anterior quedó en {respaldo.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
