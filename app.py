import streamlit as st
from base_conocimiento import HECHOS_CULTIVOS, HECHOS_SUELOS, HECHOS_VALLES
from motor_inferencia import evaluar_riego

# Configuración de la página
st.set_page_config(page_title="HydroExpert-Ensenada", page_icon="💧", layout="centered")

st.title("💧 HydroExpert-Ensenada v1.0")
st.markdown("Sistema Experto para la optimización del riego agrícola en los valles de Ensenada, B.C.")
st.divider()

# Formulario de entrada de hechos
st.subheader("1. Ingrese los datos de su parcela")
col1, col2 = st.columns(2)

with col1:
    valle = st.selectbox("Valle Agrícola:", list(HECHOS_VALLES.keys()))
    cultivo = st.selectbox("Cultivo:", list(HECHOS_CULTIVOS.keys()))

with col2:
    suelo = st.selectbox("Tipo de Suelo:", list(HECHOS_SUELOS.keys()))
    etapa = st.selectbox("Etapa Fenológica:", ["Inicial", "Desarrollo", "Maduracion"])

# Botón de inferencia
if st.button("Generar Recomendación de Riego", type="primary", use_container_width=True):
    resultado = evaluar_riego(valle, cultivo, suelo, etapa)
    
    st.divider()
    st.subheader("2. Diagnóstico y Plan de Riego")
    
    # Métricas principales
    m1, m2 = st.columns(2)
    m1.metric("Frecuencia Recomendada", resultado["frecuencia"])
    m2.metric("Estrategia Sugerida", resultado["estrategia"])
    
    # Alertas
    if "ALERTA" in resultado["alerta"]:
        st.warning(resultado["alerta"])
    else:
        st.success(resultado["alerta"])
        
    # Módulo de Explicación (Clave para Sistemas Expertos)
    with st.expander("🔍 Ver explicación del razonamiento (Módulo de Explicación)", expanded=True):
        st.write(f"**Reglas disparadas:** `{', '.join(resultado['reglas_activadas'])}`")
        for motivo in resultado["explicacion"]:
            st.write(f"- {motivo}")