"""Prueba mínima de la conexión con el modelo real: dos llamadas cortas. No imprime la clave."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from orbitair import llm  # noqa: E402  (carga el .env)

if llm.MOCK:
    sys.exit("Estás en modo mock. Usa: sh herramientas/real.sh herramientas/probar_modelo.py")
if not os.getenv("OPENAI_API_KEY"):
    sys.exit("Falta OPENAI_API_KEY en el archivo .env de este repo.")

TOOL = {"type": "function", "function": {"name": "consultar_vuelo", "description": "Estado de un vuelo.",
        "parameters": {"type": "object", "properties": {"codigo_vuelo": {"type": "string"}},
                       "required": ["codigo_vuelo"]}}}
try:
    print(f"Modelo: {llm.MODELO}")
    r = llm.completar_con_tools([{"role": "user", "content": "Saluda en una frase corta."}])
    print(f"✓ texto: {r.texto}")
    r2 = llm.completar_con_tools([{"role": "user", "content": "¿Cómo va el vuelo OA1203?"}], [TOOL],
                                 tool_choice={"type": "function", "function": {"name": "consultar_vuelo"}})
    print(f"✓ herramienta pedida: {[(t.nombre, t.argumentos) for t in r2.tool_calls]}")
    print(f"✓ tokens: {r.tokens_in + r2.tokens_in} de entrada · {r.tokens_out + r2.tokens_out} de salida"
          f" · costo estimado ${r.costo_usd + r2.costo_usd:.6f}")
except Exception as e:
    sys.exit(f"✗ {type(e).__name__}: {str(e)[:400]}")
