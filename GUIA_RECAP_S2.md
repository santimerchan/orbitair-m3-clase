# Guía de recap · Sesión 2 (LangGraph) · primeros 15 min de la Sesión 3

**Hilo conductor:** el mismo agente de la sesión 1, ahora como grafo. Cada ejercicio termina con la misma frase:
**"en la sesión 1 eso era ___; en LangGraph es ___"**.

Rama: `clase-2` · Terminal 2 · los comandos usan `uv run`.

---

## 0. Antes de clase (ensayo, 10 min)

```bash
cd /Users/smerchan/Desktop/Personal/Henry/ai_engineering/m3/orbitair-m3-clase
git branch --show-current                         # debe decir: clase-2
uv run starter/c2/01_migrar_a_langgraph.py        # al final: "Misma trayectoria en 13/13"
uv run starter/c2/02_checkpoints.py
uv run starter/c2/03_human_in_the_loop.py
uv run starter/c2/04_streaming.py
uv run starter/c2/05_debug_grafo.py
ls results
```

Checklist (marca al terminar):

- [ ] `results/c2_migracion.md` existe y dice 13/13
- [ ] `results/c2_grafo.mmd` existe y ya está pegado en mermaid.live
- [ ] `results/c2_grafo_sin_control.mmd` existe
- [ ] Arriba de la salida: ¿aparece `ORBITAIR_MOCK=1`? (sí = guion determinista; no = modelo real, los textos varían)
- [ ] Anoté los números reales donde el guion dice `[N]`

Ventanas abiertas: esta guía · `starter/orbitair/grafo.py` · `results/c2_migracion.md` · mermaid.live · las 4 diapositivas.

---

## 1. Tabla resumen: sesión 1 vs LangGraph (muéstrala en pantalla)

| Necesidad | Sesión 1 (loop a mano) | Sesión 2 (LangGraph) |
|---|---|---|
| Ver cómo decide el agente | Está escondido en un `while True` con `return` | Nodos y flechas: se dibuja (Mermaid) |
| Reglas de parada | Un `if` dentro del loop | Un nodo `control` que se evalúa antes de cada llamada al modelo |
| Memoria de la conversación | Se arma a mano (`Sesion`) | El checkpointer guarda el estado por `thread_id` |
| Sobrevivir a un reinicio | No | Sí, con SQLite |
| Pausar para que un humano apruebe | Muy difícil | `interrupt()` + `Command(resume=...)` |
| Que el pasajero vea progreso | Pantalla vacía hasta el final | `stream()`: eventos mientras corre |
| Depurar | Leer logs y adivinar | Dibujar el grafo y leer la historia del estado |

**Dónde quedó cada `if` del loop de la sesión 1** (`starter/orbitair/grafo.py`):

- "¿Debo parar?" → nodo `control` (`ruta_control`, línea 167)
- "¿El modelo respondió sin pedir herramientas?" → `ruta_agente`, línea 178 (`"fin"`)
- "¿La herramienta es sensible?" → `ruta_agente` (`"aprobacion"`)
- "¿Error duro?" → `ruta_herramientas`, línea 171 (`"escalar"`)
- "Armar la respuesta de cierre" → nodo `cierre`

**Honestidad (dilo, genera confianza):** LangGraph agrega código y conceptos nuevos. Para un loop simple de una sola pasada, la sesión 1 alcanza. Se justifica cuando hace falta pausar, guardar, mostrar progreso o depurar.

---

## 2. Guion minuto a minuto

### 0:00–1:00 · Apertura (abre `grafo.py`, líneas 10–17)

> "En la sesión 1 el agente era un `while True` con `return` escondidos. En la sesión 2 esa misma lógica la convertimos en un grafo: cajas, que se llaman nodos, y flechas, que se llaman aristas. Mismo comportamiento, pero ahora podemos verlo, pausarlo y guardarlo. Vamos a repasar los cinco ejercicios."

### 1:00–4:00 · Ej. 1 · Migrar el loop a un grafo

Abre mermaid.live, luego corre:

```bash
uv run starter/c2/01_migrar_a_langgraph.py --id A-02
```

> "Cada caja es un nodo. `control` revisa las reglas de parada, `agente` habla con el modelo, `herramientas` ejecuta, `cierre` y `escalar` terminan. Las flechas con bifurcación son decisiones: después de `agente`, ¿pidió herramientas o no?"
>
> "Esta salida es el recorrido de una consulta, nodo por nodo."

Abre `results/c2_migracion.md`:

> "Comparamos las 13 consultas con el agente de la sesión 1 y con el grafo. Comparamos la **trayectoria**: qué herramientas usó, en qué orden, cómo terminó y cuántos pasos dio. No comparamos el texto, porque el modelo puede redactar distinto cada vez. Aquí dice [lee el resumen del final]. Mismo comportamiento."
>
> **Ventaja:** "En la sesión 1 la lógica estaba escondida en un loop; en LangGraph la podemos dibujar y señalar con el dedo."

### 4:00–7:00 · Ej. 2 · Checkpoints

```bash
uv run starter/c2/02_checkpoints.py --turno 1
uv run starter/c2/02_checkpoints.py --turno 2
```

> "Un checkpoint es una foto del estado, que se guarda después de cada paso. La foto se guarda por `thread_id`, que es el número de la conversación."
>
> "Fíjense en el turno 2. Es un proceso nuevo, y dice 'al abrir: el thread ya tiene [N] mensajes guardados'. El grafo recordó la conversación porque estaba en la base de datos SQLite, no en la memoria del programa."
>
> **Ventaja:** "En la sesión 1 armábamos el historial a mano; ahora lo hace el checkpointer y además sobrevive a un reinicio."

Si sobra tiempo: `uv run starter/c2/02_checkpoints.py --parte C`

> "Cada fila es una foto. Se puede volver a una y re-ejecutar desde ahí."

### 7:00–10:00 · Ej. 3 · Human-in-the-loop (diapositiva "Con la tabla, pensemos…")

```bash
uv run starter/c2/03_human_in_the_loop.py --pausar
uv run starter/c2/03_human_in_the_loop.py --reanudar aprobar
```

> "`iniciar_reembolso` es la primera herramienta que escribe en la base. Por eso el grafo se detiene con `interrupt()` y espera a un supervisor. Fíjense: mientras está en pausa, la lista de reembolsos dice 'ninguno'."
>
> "Ahora reanudo en otro proceso, aprobando. Se crea el reembolso."

Abre `grafo.py:244` (`nodo_aprobacion`) y responde las 3 preguntas de la diapositiva:

1. **¿Qué herramientas piden aprobación?**
   > "Las que escriben o no se pueden deshacer: aquí, `iniciar_reembolso`. Las de solo lectura, como `consultar_vuelo`, `rastrear_valija` o `consultar_reserva`, no. Si todo pidiera aprobación, el agente no serviría."
2. **¿Qué pasa con el código antes de `interrupt()` al reanudar?**
   > "El nodo se ejecuta de nuevo desde el principio. Todo lo que esté antes de `interrupt()` se repite, así que solo puede ser código seguro de repetir. Si ahí cobráramos o escribiéramos en la base, lo haríamos dos veces."
3. **¿Por qué el rechazo vuelve al modelo como observación?**
   > "Porque el modelo pidió una herramienta y espera una respuesta a ese pedido. Si no se la damos, la conversación queda inconsistente. Al devolverle 'rechazado', el modelo entiende por qué no se hizo y se lo explica al pasajero."

> **Ventaja:** "En la sesión 1 no había una forma limpia de detenerse a mitad de camino y retomar horas después. Aquí es una línea: `interrupt()`."

Para mostrar `editar`: repite `--pausar` y luego `--reanudar editar --monto 206`. Una pausa se usa una sola vez.

### 10:00–12:00 · Ej. 4 · Streaming (diapositiva del Ej. 4)

```bash
uv run starter/c2/04_streaming.py --id A-11 --fallas
```

> "`invoke` devuelve todo al final y el pasajero mira una pantalla vacía. `stream` emite eventos mientras corre. Hay tres modos: `updates` dice qué cambió después de cada nodo, `values` muestra el estado completo, y `custom` muestra mensajes de progreso como 'consultando…'."
>
> "Inyectamos fallas a propósito en la herramienta de valijas. Fíjense en las líneas `[custom]`: 'sin respuesta, reintento'. Debería fallar dos veces y funcionar a la tercera. El tiempo total no cambia, pero el pasajero siente que avanza."
>
> "`custom` sirve para la app del pasajero; `updates` y `values` para quien depura."
>
> **Ventaja:** "En la sesión 1 el pasajero esperaba a ciegas; aquí ve el progreso desde el primer paso."

### 12:00–14:30 · Ej. 5 · Debugging (diapositiva del Ej. 5)

```bash
uv run starter/c2/05_debug_grafo.py
```

> "Alguien 'simplificó' el grafo y sacó el nodo `control`. Miren las aristas del grafo sin control: `herramientas→agente` y `agente→herramientas`. Es un ciclo que solo el modelo puede romper."
>
> "El resultado es `GraphRecursionError`. Ese error solo dice que se pasó de un límite. La historia del estado dice más: [señala la tabla step a step] el modelo pide **la misma llamada** una y otra vez. El diagnóstico impreso dice [lee 'N llamadas, 1 distinta']."
>
> "Subir el límite no arregla nada, solo demora el corte. `recursion_limit` corta con una excepción, sin respuesta para el pasajero, y no sabe nada de costo ni de repeticiones. El arreglo es el nodo `control`, y ahora el caso termina con `parada=repetida`."
>
> **Ventaja:** "Un bug de flujo se diagnostica mirando el dibujo y la historia, no adivinando."

### 14:30–15:00 · Cierre y puente (diapositiva "Entregable")

> "Lo que debe quedar claro de la sesión 2: el agente ahora es un grafo con estado guardado; `iniciar_reembolso` nunca se ejecuta sin una decisión humana; y un bug se diagnostica leyendo el estado, no subiendo el límite. Hoy ese grafo tiene un solo agente. En la sesión 3 ponemos varios, coordinados por un orquestador."

---

## 3. Si algo falla en vivo

- **Modelo real no propone el reembolso (Ej. 3):** repite `--pausar`. El script lo avisa.
- **`--reanudar` dice "No hay nada pendiente":** corre primero `--pausar`.
- **Los números cambian entre corridas con modelo real:** es normal. Di: "lo que importa es la trayectoria, no el texto".
- **Se acaba el tiempo:** salta Ej. 2 parte C y el modo `values` del Ej. 4. Nunca saltes la tabla de la sección 1.
