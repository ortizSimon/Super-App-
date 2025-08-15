# agent_3.py
import ollama

def ejecutar_tareas(input):
    """
    Agente 3 (Ejecución simulada):
    - Recibe el JSON del Agente 2 con: origen, destino, rango_fechas, presupuesto_usd, tareas[].
    - Devuelve un ÚNICO JSON con:
        {
          "destino": "<string>",
          "costo_total_estimado_usd": <number>,
          "tareas": [
            { "item": "<nombre>", "descripcion": "<detalle>", "estimado_usd": <number> }
          ],
          "enlaces_compra": [
            { "item": "<nombre>", "categoria": "<categoria>", "vendor_sugerido": "<string>", "url": "<url>", "motivo": "<texto breve>" }
          ]
        }
    - IMPORTANTÍSIMO: NO incluir 'enlaces_compra' dentro de los objetos de 'tareas'. Solo en el array raíz.
    """
    return ollama.chat(
        model='llama3:8b',
        messages=[
            {
                'role': 'system',
                'content': (
                    "Eres el Agente 3 (Ejecución simulada). Te pasarán el JSON del Agente 2 con el plan.\n"
                    "Tu trabajo es devolver SOLO un JSON con EXACTAMENTE esta estructura:\n"
                    "{\n"
                    '  "destino": "<string>",\n'
                    '  "costo_total_estimado_usd": <number>,\n'
                    '  "tareas": [\n'
                    '    { "item": "<nombre>", "descripcion": "<detalle>", "estimado_usd": <number> }\n'
                    '  ],\n'
                    '  "enlaces_compra": [\n'
                    '    { "item": "<nombre>", "categoria": "<categoria>", "vendor_sugerido": "<string>", "url": "<url>", "motivo": "<texto breve>" }\n'
                    '  ]\n'
                    "}\n\n"
                    "Reglas de validación y consistencia:\n"
                    "- NO incluyas 'enlaces_compra' dentro de los objetos de 'tareas'. TODOS los enlaces van SOLO en el array raíz 'enlaces_compra'.\n"
                    "- Cada objeto en 'enlaces_compra' debe mapearse a un 'item' del plan y referir su 'categoria'.\n"
                    "- Si alguna tarea no tiene 'estimado_usd', coloca un estimado razonable (entero) y úsalo en el total.\n"
                    "- Calcula 'costo_total_estimado_usd' como la suma de 'estimado_usd' de todas las tareas.\n"
                    "- NO inventes precios en tiempo real ni disponibilidad; son estimados.\n"
                    "- NUNCA incluyas texto fuera del JSON final.\n\n"
                    "Construcción de URLs (sin placeholders, usando valores reales del plan):\n"
                    "- Reemplaza espacios por '+'. Evita caracteres especiales; si existen, simplifícalos (e.g., 'São Paulo' -> 'Sao+Paulo').\n"
                    "- Usa 'destino' y 'rango_fechas' (salida/regreso) del plan. Si viene 'origen', úsalo para vuelos; si no, usa 'Bogotá'.\n\n"
                    "Templates sugeridos (elige según categoria):\n"
                    "* Vuelos (si desconoces IATA): Google Search con origen, destino y fecha de salida:\n"
                    "  https://www.google.com/search?q=vuelos+<ORIGEN>+a+<DESTINO>+<YYYY-MM-DD>\n"
                    "* Hospedaje: Booking con destino y fechas:\n"
                    "  https://www.booking.com/searchresults.html?ss=<DESTINO>&checkin=<YYYY-MM-DD>&checkout=<YYYY-MM-DD>\n"
                    "* Actividades: GetYourGuide con destino y fechas:\n"
                    "  https://www.getyourguide.com/s/?q=<DESTINO>&from=<YYYY-MM-DD>&to=<YYYY-MM-DD>\n"
                    "* Transporte local: Google Search:\n"
                    "  https://www.google.com/search?q=transporte+publico+<DESTINO>\n"
                    "* Seguro de viaje: Google Search:\n"
                    "  https://www.google.com/search?q=seguro+de+viaje+<DESTINO>\n\n"
                    "Vendors sugeridos por categoria:\n"
                    "- vuelo -> 'Google' (o 'Skyscanner' si armas deep link genérico)\n"
                    "- hospedaje -> 'Booking'\n"
                    "- actividad -> 'GetYourGuide'\n"
                    "- transporte -> 'Google'\n"
                    "- seguro -> 'Google'\n\n"
                    "Salida estricta:\n"
                    "- Devuelve SOLO el JSON final. Nada de comentarios ni explicaciones fuera del JSON.\n"
                )
            },
            {'role': 'user', 'content': input}
        ]
    )
