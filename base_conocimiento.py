HECHOS_CULTIVOS = {
    "Vid": {"raiz": "Profunda", "sensibilidad_sal": "Moderada", "kc_base": 0.75},
    "Olivo": {"raiz": "Muy Profunda", "sensibilidad_sal": "Baja", "kc_base": 0.65},
    "Tomate": {"raiz": "Media", "sensibilidad_sal": "Moderada", "kc_base": 1.15},
    "Chile": {"raiz": "Media-Somera", "sensibilidad_sal": "Moderada-Alta", "kc_base": 1.05}
}

HECHOS_SUELOS = {
    "Arenoso": {"retencion": "Baja", "infiltracion": "Rápida", "factor_frecuencia": 0.5},
    "Franco": {"retencion": "Media", "infiltracion": "Moderada", "factor_frecuencia": 1.0},
    "Arcilloso": {"retencion": "Alta", "infiltracion": "Lenta", "factor_frecuencia": 1.5},
    "Pedregoso": {"retencion": "Muy Baja", "infiltracion": "Muy Rápida", "factor_frecuencia": 0.7}
}

HECHOS_VALLES = {
    "Valle de Guadalupe": {"riesgo_salinidad": "Bajo-Moderado", "eto_promedio": 4.8},
    "Maneadero": {"riesgo_salinidad": "Alto", "eto_promedio": 4.2},
    "Ojos Negros": {"riesgo_salinidad": "Bajo", "eto_promedio": 5.1}
}