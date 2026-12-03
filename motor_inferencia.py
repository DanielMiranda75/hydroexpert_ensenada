from base_conocimiento import HECHOS_CULTIVOS, HECHOS_SUELOS, HECHOS_VALLES

def evaluar_riego(valle: str, cultivo: str, suelo: str, etapa: str) -> dict:
    # Recuperar propiedades de los hechos
    info_cultivo = HECHOS_CULTIVOS[cultivo]
    info_suelo = HECHOS_SUELOS[suelo]
    info_valle = HECHOS_VALLES[valle]

    respuesta = {
        "frecuencia": "",
        "estrategia": "",
        "tecnica": "Riego por Goteo",
        "alerta": "Ninguna. Parámetros hídricos dentro de rango normal.",
        "reglas_activadas": [],
        "explicacion": []
    }

    # --- EVALUACIÓN DE REGLAS PRINCIPALES ---
    
    # R1: Vid + Maduración + Franco
    if cultivo == "Vid" and etapa == "Maduracion" and suelo == "Franco":
        respuesta["frecuencia"] = "Cada 5 a 7 días"
        respuesta["estrategia"] = "Riego Deficitario Controlado (RDC)"
        respuesta["reglas_activadas"].append("R1")
        respuesta["explicacion"].append(
            "En etapa de maduración sobre suelo franco, restringir el riego concentra azúcares y polifenoles en la uva."
        )

    # R2: Vid + Maduración + Arenoso
    elif cultivo == "Vid" and etapa == "Maduracion" and suelo == "Arenoso":
        respuesta["frecuencia"] = "Cada 3 días"
        respuesta["estrategia"] = "Riego Moderado"
        respuesta["reglas_activadas"].append("R2")
        respuesta["explicacion"].append(
            "El suelo arenoso tiene baja retención de humedad; se acorta el intervalo para evitar estrés hídrico severo."
        )

    # R3: Tomate + Desarrollo + Arenoso
    elif cultivo == "Tomate" and etapa == "Desarrollo" and suelo == "Arenoso":
        respuesta["frecuencia"] = "Diario (1 a 2 pulsos cortos)"
        respuesta["estrategia"] = "Alta Frecuencia"
        respuesta["reglas_activadas"].append("R3")
        respuesta["explicacion"].append(
            "El tomate en desarrollo demanda alta humedad constante y el suelo arenoso infiltra rápido."
        )

    # R5: Olivo + Pedregoso
    elif cultivo == "Olivo" and suelo == "Pedregoso":
        respuesta["frecuencia"] = "Cada 8 a 10 días"
        respuesta["estrategia"] = "Riego Profundo Espaciado"
        respuesta["reglas_activadas"].append("R5")
        respuesta["explicacion"].append(
            "El olivo tolera sequía y sus raíces muy profundas aprovechan la humedad retenida entre rocas."
        )

    # R6: Chile + Desarrollo + Arcilloso
    elif cultivo == "Chile" and etapa == "Desarrollo" and suelo == "Arcilloso":
        respuesta["frecuencia"] = "Cada 3 a 4 días"
        respuesta["estrategia"] = "Riego Pesado Controlado"
        respuesta["reglas_activadas"].append("R6")
        respuesta["explicacion"].append(
            "Los suelos arcillosos retienen mucha agua; espaciar el riego evita asfixia radicular y hongos."
        )

    # Regla de respaldo (General)
    else:
        respuesta["frecuencia"] = "Cada 2 a 3 días"
        respuesta["estrategia"] = "Riego Estándar Ajustado"
        respuesta["reglas_activadas"].append("R_BASE")
        respuesta["explicacion"].append(
            f"Cálculo basado en retención {info_suelo['retencion'].lower()} del suelo y demanda base (Kc={info_cultivo['kc_base']})."
        )

    # --- EVALUACIÓN DE REGLAS SECUNDARIAS (ALERTAS REGIONALES) ---
    
    # R4: Alerta de Salinidad en Maneadero para hortalizas
    if valle == "Maneadero" and cultivo in ["Tomate", "Chile"]:
        respuesta["alerta"] = "⚠️ ALERTA DE SALINIDAD: Aplicar +15% de lámina para fracción de lixiviación."
        respuesta["reglas_activadas"].append("R4")
        respuesta["explicacion"].append(
            "El acuífero de Maneadero presenta conductividad eléctrica elevada; se requiere lavar sales de la raíz."
        )

    return respuesta