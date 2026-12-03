import streamlit as st
from base_conocimiento import HECHOS_CULTIVOS, HECHOS_SUELOS, HECHOS_VALLES
from motor_inferencia import evaluar_riego

# 1. Configuración general de la página
st.set_page_config(
    page_title="HydroExpert-Ensenada | Sistema Experto Agrícola",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Estilos CSS avanzados
st.markdown("""
    <style>
    .hero-banner {
        background: linear-gradient(135deg, #0C4A6E 0%, #0284C7 55%, #0D9488 100%);
        padding: 2rem 2.2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 6px 20px rgba(2, 132, 199, 0.18);
    }
    .hero-banner h1 {
        margin: 0;
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.02em;
    }
    .hero-banner p {
        margin: 0.4rem 0 0 0;
        font-size: 1.05rem;
        opacity: 0.92;
    }
    .badge-header {
        background-color: rgba(255, 255, 255, 0.2);
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.6rem;
    }
    .kpi-card {
        background-color: #FFFFFF;
        padding: 1.3rem;
        border-radius: 12px;
        border-top: 4px solid #0284C7;
        box-shadow: 0 3px 12px rgba(0, 0, 0, 0.05);
        height: 100%;
    }
    .kpi-title {
        font-size: 0.8rem;
        color: #64748B;
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.05em;
    }
    .kpi-main {
        font-size: 1.35rem;
        color: #0F172A;
        font-weight: 800;
        margin: 0.4rem 0;
    }
    .kpi-sub {
        font-size: 0.85rem;
        color: #475569;
    }
    .rule-pill {
        display: inline-block;
        background-color: #DBEAFE;
        color: #1E40AF;
        padding: 0.25rem 0.8rem;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.85rem;
        margin-right: 0.4rem;
        border: 1px solid #93C5FD;
    }
   .step-box {
    background-color: #1E293B;
    color: #F8FAFC !important;
    border-left: 4px solid #0D9488;
    padding: 0.9rem 1.1rem;
    border-radius: 0 8px 8px 0;
    margin-bottom: 0.6rem;
    font-size: 0.95rem;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

# 3. Barra Lateral (Panel de Control Detallado)
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4249/4249907.png", width=68)
    st.markdown("## Configuración de Parcela")
    st.caption("Ingrese los hechos iniciales para alimentar el motor de inferencia.")
    st.divider()

    valle = st.selectbox(
        "📍 Valle Agrícola (Ensenada)",
        list(HECHOS_VALLES.keys()),
        help="Define la Evapotranspiración de referencia (ETo) y el riesgo de salinidad del acuífero."
    )
    cultivo = st.selectbox(
        "🌱 Cultivo Establecido",
        list(HECHOS_CULTIVOS.keys()),
        help="Determina el coeficiente de cultivo (Kc) y profundidad radicular."
    )
    suelo = st.selectbox(
        "🪨 Textura del Suelo",
        list(HECHOS_SUELOS.keys()),
        help="Condiciona la capacidad de campo, retención de humedad e infiltración."
    )
    etapa = st.selectbox(
        "📅 Etapa Fenológica",
        ["Inicial", "Desarrollo", "Maduracion"],
        help="Fase de crecimiento actual de la planta."
    )

    st.divider()
    st.markdown("### 📐 Dimensionamiento")
    hectareas = st.slider("Superficie a regar (Hectáreas)", min_value=0.5, max_value=50.0, value=5.0, step=0.5)
    sistema_riego = st.radio("Tecnología instalada:", ["Goteo (90% eficiencia)", "Microaspersión (80% eficiencia)"])

    st.divider()
    st.caption("🎓 **HydroExpert-Ensenada**\n\nMotor: Encadenamiento Hacia Adelante\nNormativa: FAO-56 / INIFAP / CONAGUA")

# 4. Encabezado Principal
st.markdown("""
    <div class="hero-banner">
        <div class="badge-header">SISTEMA EXPERTO BASADO EN REGLAS</div>
        <h1>💧 HydroExpert-Ensenada v1.0</h1>
        <p>Diagnóstico Agronómico, Cálculo de Lámina Hídrica y Recomendación de Riego para los Valles de Ensenada, B.C.</p>
    </div>
""", unsafe_allow_html=True)

# Ejecutar el motor de inferencia
resultado = evaluar_riego(valle, cultivo, suelo, etapa)
datos_c = HECHOS_CULTIVOS[cultivo]
datos_s = HECHOS_SUELOS[suelo]
datos_v = HECHOS_VALLES[valle]

# Cálculos técnicos complementarios basados en los hechos
factor_etapa = {"Inicial": 0.65, "Desarrollo": 1.0, "Maduracion": 0.80}[etapa]
kc_ajustado = round(datos_c["kc_base"] * factor_etapa, 2)
etc_diaria = round(datos_v["eto_promedio"] * kc_ajustado, 2)  # mm/día (equivale a L/m²/día)

# Ajuste por fracción de lixiviación si hay alerta de salinidad (Regla R4)
factor_salinidad = 1.15 if "ALERTA" in resultado["alerta"] else 1.0
eficiencia = 0.90 if "Goteo" in sistema_riego else 0.80

lamina_bruta_mm = round((etc_diaria * factor_salinidad) / eficiencia, 2)
volumen_total_m3 = round(lamina_bruta_mm * 10 * hectareas, 1)  # 1 mm = 10 m³/ha

# 5. Pestañas de Navegación
tab1, tab2, tab3 = st.tabs([
    "📊 Diagnóstico y Plan de Riego",
    "📈 Análisis Edáfico y Comparativa",
    "⚙️ Base de Conocimiento y Reglas"
])

# ==================== PESTAÑA 1: DIAGNÓSTICO ====================
with tab1:
    # Cinta de contexto rápido
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.info(f"**Zona:** {valle}")
    c2.info(f"**Cultivo:** {cultivo}")
    c3.info(f"**Suelo:** {suelo}")
    c4.info(f"**Etapa:** {etapa}")
    c5.info(f"**Área:** {hectareas} ha")

    st.markdown("### 1. Resultados del Motor de Inferencia")

    # 4 Tarjetas KPI detalladas
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title">⏱️ Frecuencia Sugerida</div>
                <div class="kpi-main">{resultado['frecuencia']}</div>
                <div class="kpi-sub">Infiltración: {datos_s['infiltracion']}</div>
            </div>
        """, unsafe_allow_html=True)

    with k2:
        st.markdown(f"""
            <div class="kpi-card" style="border-top-color: #0D9488;">
                <div class="kpi-title">🎯 Estrategia Agronómica</div>
                <div class="kpi-main">{resultado['estrategia']}</div>
                <div class="kpi-sub">Raíz: {datos_c['raiz']}</div>
            </div>
        """, unsafe_allow_html=True)

    with k3:
        st.markdown(f"""
            <div class="kpi-card" style="border-top-color: #2563EB;">
                <div class="kpi-title">💧 Lámina Bruta Diaria</div>
                <div class="kpi-main">{lamina_bruta_mm} mm/día</div>
                <div class="kpi-sub">ETc neta: {etc_diaria} mm/día (Kc={kc_ajustado})</div>
            </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
            <div class="kpi-card" style="border-top-color: #7C3AED;">
                <div class="kpi-title">🚜 Volumen Total Parcela</div>
                <div class="kpi-main">{volumen_total_m3:,.1f} m³/día</div>
                <div class="kpi-sub">Para {hectareas} ha ({sistema_riego.split()[0]})</div>
            </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Alerta Regional
    if "ALERTA" in resultado["alerta"]:
        st.warning(f"**Diagnóstico de Calidad Hídrica:** {resultado['alerta']} *(Se ha sumado +15% al cálculo de volumen diario)*", icon="⚠️")
    else:
        st.success(f"**Diagnóstico de Calidad Hídrica:** {resultado['alerta']}", icon="✅")

    # Módulo de Explicación Detallado (Traza de Razonamiento)
    st.markdown("### 2. Módulo de Explicación (Traza de Razonamiento)")
    with st.container(border=True):
        col_exp1, col_exp2 = st.columns([1, 2])
        
        with col_exp1:
            st.markdown("**Reglas Disparadas:**")
            badges = "".join([f"<span class='rule-pill'>{r}</span>" for r in resultado["reglas_activadas"]])
            st.markdown(badges, unsafe_allow_html=True)
            st.write("")
            st.markdown("**Hechos Evaluados:**")
            st.code(
                f"valle   = '{valle}'\n"
                f"cultivo = '{cultivo}'\n"
                f"suelo   = '{suelo}'\n"
                f"etapa   = '{etapa}'",
                language="python"
            )

        with col_exp2:
            st.markdown("**Justificación Técnica del Sistema Experto:**")
            for idx, motivo in enumerate(resultado["explicacion"], 1):
                st.markdown(f"<div class='step-box'><b>Paso {idx}:</b> {motivo}</div>", unsafe_allow_html=True)
            
            st.caption(
                f"💡 *Nota de cálculo:* La lámina bruta ({lamina_bruta_mm} mm) considera una evapotranspiración "
                f"de referencia de {datos_v['eto_promedio']} mm/día en {valle}, ajustada por eficiencia de riego del {int(eficiencia*100)}%."
            )

# ==================== PESTAÑA 2: ANÁLISIS Y GRÁFICAS ====================
with tab2:
    st.markdown("### Análisis Comparativo de Demanda Hídrica y Suelo")
    
    col_g1, col_g2 = st.columns([3, 2])

    with col_g1:
        with st.container(border=True):
            st.markdown(f"#### Demanda Hídrica por Cultivo en {valle} (mm/día)")
            st.caption("Comparación de evapotranspiración del cultivo (ETc) en la etapa actual frente a otros cultivos locales.")
            
            # Construir diccionario para gráfica nativa de Streamlit
            comparativa_cultivos = {
                c: round(datos_v["eto_promedio"] * HECHOS_CULTIVOS[c]["kc_base"] * factor_etapa, 2)
                for c in HECHOS_CULTIVOS
            }
            st.bar_chart(comparativa_cultivos, color="#0284C7")

    with col_g2:
        with st.container(border=True):
            st.markdown(f"#### Perfil del Suelo: {suelo}")
            
            # Barras visuales de retención e infiltración
            nivel_retencion = {"Muy Baja": 15, "Baja": 30, "Media": 60, "Alta": 90}[datos_s["retencion"]]
            nivel_infiltracion = {"Lenta": 25, "Moderada": 55, "Rápida": 80, "Muy Rápida": 95}[datos_s["infiltracion"]]

            st.write(f"**Capacidad de Retención de Humedad:** {datos_s['retencion']}")
            st.progress(nivel_retencion)

            st.write(f"**Velocidad de Infiltración:** {datos_s['infiltracion']}")
            st.progress(nivel_infiltracion)

            st.divider()
            st.markdown(f"**Sensibilidad del {cultivo} a Sales:** `{datos_c['sensibilidad_sal']}`")
            st.markdown(f"**Riesgo Salino del Valle ({valle}):** `{datos_v['riesgo_salinidad']}`")

# ==================== PESTAÑA 3: BASE DE CONOCIMIENTO ====================
with tab3:
    st.markdown("### Auditoría de la Base de Conocimiento (Transparencia)")
    st.caption("Esta sección expone los hechos y reglas de producción almacenados en el sistema experto.")

    col_b1, col_b2 = st.columns(2)
    with col_b1:
        with st.container(border=True):
            st.markdown("#### Diccionario de Hechos: Cultivos")
            st.json(HECHOS_CULTIVOS)
        with st.container(border=True):
            st.markdown("#### Diccionario de Hechos: Valles de Ensenada")
            st.json(HECHOS_VALLES)

    with col_b2:
        with st.container(border=True):
            st.markdown("#### Diccionario de Hechos: Suelos")
            st.json(HECHOS_SUELOS)
        with st.container(border=True):
            st.markdown("#### Resumen de Reglas Activas en Motor")
            st.markdown("""
            * **R1:** Vid + Maduración + Franco $\\rightarrow$ *Riego Deficitario Controlado (5-7 días)*
            * **R2:** Vid + Maduración + Arenoso $\\rightarrow$ *Riego Moderado (cada 3 días)*
            * **R3:** Tomate + Desarrollo + Arenoso $\\rightarrow$ *Alta Frecuencia (Diario)*
            * **R4:** Maneadero + (Tomate o Chile) $\\rightarrow$ *Alerta Salinidad (+15% lixiviación)*
            * **R5:** Olivo + Pedregoso $\\rightarrow$ *Riego Profundo Espaciado (8-10 días)*
            * **R6:** Chile + Desarrollo + Arcilloso $\\rightarrow$ *Riego Pesado Controlado (3-4 días)*
            * **R_BASE:** Combinaciones estándar $\\rightarrow$ *Riego Estándar Ajustado (2-3 días)*
            """)