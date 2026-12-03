#!/bin/sh
# Corre UN comando con el modelo real (cuesta dinero). El .env sigue en modo mock.
#   sh herramientas/real.sh herramientas/probar_modelo.py
#   sh herramientas/real.sh src/c2/01_migrar_a_langgraph.py
cd "$(dirname "$0")/.." || exit 1
[ $# -gt 0 ] || { echo "Uso: sh herramientas/real.sh <script.py> [opciones]"; exit 1; }
echo "⚠ Modelo REAL: se envían los datos del caso a OpenAI y cada llamada se cobra."
ORBITAIR_MOCK=0 LANGSMITH_TRACING=false exec env -u VIRTUAL_ENV uv run "$@"
