
import streamlit as st

# CONFIGURACIÓN
st.set_page_config(
    page_title="Traductor Secreto",
    page_icon="🔐",
    layout="centered"
)

# DECORACIÓN CSS
st.markdown("""
<style>

body {
    background-color: #0f172a;
}

.main {
    background: linear-gradient(180deg, #111827, #1e293b);
    padding: 30px;
    border-radius: 20px;
}

h1 {
    text-align: center;
    color: #38bdf8;
    font-size: 45px;
}

p {
    color: white;
}

textarea {
    border-radius: 15px !important;
    border: 2px solid #38bdf8 !important;
}

.stButton button {
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    color: white;
    border-radius: 12px;
    height: 55px;
    width: 100%;
    font-size: 20px;
    border: none;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.03);
    background: linear-gradient(90deg, #3b82f6, #9333ea);
}

.resultado {
    background-color: #0f766e;
    padding: 20px;
    border-radius: 15px;
    color: white;
    font-size: 25px;
    text-align: center;
    margin-top: 20px;
    border: 2px solid #14b8a6;
}

.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 30px;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# TÍTULO
st.title("🔐 Traductor Secreto")

# TEXTO
st.write("Convierte mensajes normales en un idioma secreto increíble 👽")

# REGLAS
reglas = {
    "a": "zor",
    "e": "lek",
    "i": "tri",
    "o": "mon",
    "u": "vak"
}

# FUNCIÓN TRADUCIR
def traducir(texto):
    for letra, codigo in reglas.items():
        texto = texto.replace(letra, codigo)
    return texto

# FUNCIÓN DESCIFRAR
def descifrar(texto):
    for letra, codigo in reglas.items():
        texto = texto.replace(codigo, letra)
    return texto

# OPCIONES
modo = st.radio(
    "⚡ Selecciona un modo:",
    ["Traducir", "Descifrar"]
)

# MENSAJE
mensaje = st.text_area(
    "✍️ Escribe tu mensaje secreto:"
)

# BOTÓN
if st.button("🚀 Procesar Mensaje"):

    mensaje = mensaje.lower()

    if modo == "Traducir":
        resultado = traducir(mensaje)
    else:
        resultado = descifrar(mensaje)

    # RESULTADO BONITO
    st.markdown(f"""
    <div class="resultado">
        🔥 Resultado:<br><br>
        {resultado}
    </div>
    """, unsafe_allow_html=True)

# FINAL
st.markdown("""
<div class="footer">
✨ Crea y comparte mensajes secretos con tus amigos ✨
</div>
""", unsafe_allow_html=True)

