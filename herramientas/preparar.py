"""Deja el repo listo para una sesión con un solo comando.

    uv run python herramientas/preparar.py 3

Hace, en orden: guarda tus cambios (git stash, no se pierde nada), cambia a la rama de la
sesión, deja starter/ como al inicio con las sesiones anteriores resueltas, limpia results/,
instala dependencias, crea .env si falta (modo mock) y corre una prueba rápida.
"""
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]


def correr(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")


def exigir(paso: str, *args: str) -> str:
    p = correr(*args)
    if p.returncode != 0:
        sys.exit(f"✗ {paso}\n  comando: {' '.join(args)}\n{(p.stdout + p.stderr).strip()[-1500:]}")
    print(f"✓ {paso}")
    return p.stdout + p.stderr


def existe(rama: str) -> bool:
    return any(correr("git", "rev-parse", "--verify", "-q", r).returncode == 0 for r in (rama, f"origin/{rama}"))


def limpiar_results() -> None:
    for p in (ROOT / "results").glob("*"):
        if p.name != ".gitkeep":
            shutil.rmtree(p) if p.is_dir() else p.unlink()


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in "12345" or len(sys.argv[1]) != 1:
        sys.exit("Uso: uv run python herramientas/preparar.py SESION   (1 a 5)")
    n = int(sys.argv[1])

    if correr("git", "status", "--porcelain", "--untracked-files=no").stdout.strip():
        exigir("Tus cambios quedaron guardados (para verlos: git stash list)",
               "git", "stash", "push", "-m", f"antes de preparar la sesión {n} · {time.strftime('%Y-%m-%d %H:%M')}")
    if existe(f"clase-{n}"):
        exigir(f"Rama clase-{n}", "git", "switch", "-q", f"clase-{n}")
    base = "main" if correr("git", "rev-parse", "--verify", "-q", "main").returncode == 0 else "HEAD"
    exigir("starter/ como al inicio", "git", "restore", f"--source={base}", "--worktree", "--", "starter")
    limpiar_results()
    print("✓ results/ limpio")
    exigir("Dependencias instaladas", "uv", "sync", "-q")
    if not (ROOT / ".env").exists():
        shutil.copy(ROOT / ".env.example", ROOT / ".env")
        print("✓ .env creado en modo mock")
    if n > 1:
        exigir(f"Sesiones 1 a {n - 1} resueltas", "uv", "run", "python", "starter/resolver_hasta.py", str(n - 1))

    salida = exigir("Prueba rápida del agente", "uv", "run", "src/c1/02_loop_react.py", "--id", "A-01")
    if "1/1" not in salida:
        sys.exit("✗ La prueba rápida no dio la trayectoria esperada:\n" + salida[-800:])
    if n == 4:
        exigir("Prueba rápida del server MCP", "uv", "run", "src/c4/01_server.py")
    limpiar_results()

    if "ORBITAIR_MOCK=1" in salida:
        print("✓ Modo mock: sin costo y con los mismos números de las slides")
    else:
        print("⚠ NO estás en modo mock: se usa la API real y los números van a cambiar (revisa ORBITAIR_MOCK en .env)")
    print(f"\nSesión {n} lista.")
    print("  Terminal 1:  claude --setting-sources project,local --strict-mcp-config --permission-mode manual")
    print("  Terminal 2:  aquí corres los scripts")


if __name__ == "__main__":
    main()
