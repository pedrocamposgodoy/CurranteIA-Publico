import streamlit as st
from datetime import datetime, time

# 1. Configuración de Marca y Estética Profesional
st.set_page_config(
    page_title="CurranteIA | Inteligencia para Profesionales",
    page_icon="🤖",
    layout="wide"
)

# Estilo visual: Azul corporativo y tarjetas limpias
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    .hero {
        background-color: #1A5276;
        padding: 60px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    .card {
        background-color: #F8F9F9;
        padding: 25px;
        border-radius: 15px;
        border-top: 5px solid #2E86C1;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        height: 100%;
    }
    .stButton>button {
        background-color: #2E86C1;
        color: white;
        border-radius: 25px;
        width: 100%;
    }
    </style>
    """, unsafe_allow_html=True)

# --- NAVEGACIÓN LATERAL ---
with st.sidebar:
    st.title("🚀 CurranteIA")
    st.write("---")
    menu = st.radio("Secciones:", ["🏠 Inicio", "🛠️ Demos de Apps", "📞 Contacto"])
    st.write("---")
    st.caption("Soluciones de IA para el profesional senior.")
    st.caption("Granada, España.")

# --- SECCIÓN: INICIO ---
if menu == "🏠 Inicio":
    st.markdown("""
        <div class="hero">
            <h1 style='font-size: 50px;'>CurranteIA.com</h1>
            <p style='font-size: 20px;'>Inteligencia Artificial práctica para el profesional que pisa la calle.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="card"><h3>📊 Análisis de Datos</h3><p>Transformamos tus listados de gastos en paneles de decisión estratégica para optimizar tu beneficio.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><h3>🤖 Automatización</h3><p>Delegamos las tareas administrativas pesadas en asistentes inteligentes que trabajan por ti.</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card"><h3>🎓 Reskilling</h3><p>Capacitación práctica para profesionales con experiencia que quieren dominar la era digital.</p></div>', unsafe_allow_html=True)

    st.write("---")
    st.subheader("¿Por qué CurranteIA?")
    st.write("""
        Entendemos que el valor de un profesional senior reside en su **experiencia y criterio**. 
        Nuestro objetivo no es sustituir tu trabajo, sino eliminar el "ruido" administrativo y los procesos lentos 
        para que puedas centrarte en lo que realmente genera valor en tu negocio.
    """)

# --- SECCIÓN: DEMOS ---
elif menu == "🛠️ Demos de Apps":
    st.title("🛠️ Galería de Soluciones Inteligentes")
    st.write("Prueba estas demostraciones de herramientas diseñadas para optimizar el día a día.")
    
    tab1, tab2 = st.tabs(["📅 Agenda Peluquería", "⚡ Consultor Eléctrico"])
    
    with tab1:
        st.subheader("Demo: Gestión de Citas para Negocios")
        col_f, col_v = st.columns([1, 1])
        with col_f:
            nombre = st.text_input("Nombre del Cliente")
            serv = st.selectbox("Servicio", ["Corte", "Tinte", "Barba", "Tratamiento"])
            if st.button("Agendar Nueva Cita"):
                st.success(f"Cita guardada para {nombre}.")
        with col_v:
            st.write("**Agenda para hoy**")
            st.table([
                {"Hora": "10:00", "Cliente": "Paco Pérez", "Estado": "Confirmado"},
                {"Hora": "11:30", "Cliente": "Ana Belén", "Estado": "Pendiente"}
            ])

    with tab2:
        st.subheader("Demo: Optimizador de Potencia")
        st.write("Cálculo rápido para recomendar la potencia eléctrica ideal en locales o viviendas.")
        carga = st.slider("Carga estimada de equipos (kW)", 1.0, 15.0, 4.6)
        st.info(f"Basado en un uso simultáneo de {carga}kW, recomendamos contratar **{carga + 1.2:.1f} kW**.")

# --- SECCIÓN: CONTACTO ---
elif menu == "📞 Contacto":
    st.title("📩 Hablemos de tu Proyecto")
    st.write("¿Tienes un proceso en tu negocio que te quita demasiado tiempo? Cuéntanoslo y buscaremos la solución.")
    with st.form("contacto"):
        st.text_input("Nombre Completo")
        st.text_input("Email de contacto")
        st.text_area("¿Qué tarea te gustaría automatizar o mejorar?")
        if st.form_submit_button("Enviar Consulta"):
            st.balloons()
            st.success("Mensaje enviado. Nos pondremos en contacto contigo pronto.")
