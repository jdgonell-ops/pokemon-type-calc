import streamlit as st

# ================== TABLA DE MULTIPLICADORES (Tu lógica intacta) ==================
tabla = {
    "Normal": {"Roca": 0.5, "Fantasma": 0, "Acero": 0.5},
    "Fuego": {"Planta": 2, "Hielo": 2, "Bicho": 2, "Acero": 2, "Fuego": 0.5, "Agua": 0.5, "Roca": 0.5, "Dragón": 0.5},
    "Agua": {"Fuego": 2, "Tierra": 2, "Roca": 2, "Agua": 0.5, "Planta": 0.5, "Dragón": 0.5},
    "Planta": {"Agua": 2, "Tierra": 2, "Roca": 2, "Fuego": 0.5, "Planta": 0.5, "Veneno": 0.5, "Volador": 0.5, "Bicho": 0.5, "Dragón": 0.5, "Acero": 0.5},
    "Eléctrico": {"Agua": 2, "Volador": 2, "Eléctrico": 0.5, "Planta": 0.5, "Dragón": 0.5, "Tierra": 0},
    "Hielo": {"Planta": 2, "Tierra": 2, "Volador": 2, "Dragón": 2, "Fuego": 0.5, "Agua": 0.5, "Hielo": 0.5, "Acero": 0.5},
    "Lucha": {"Normal": 2, "Hielo": 2, "Roca": 2, "Siniestro": 2, "Acero": 2, "Veneno": 0.5, "Volador": 0.5, "Psíquico": 0.5, "Bicho": 0.5, "Hada": 0.5, "Fantasma": 0},
    "Veneno": {"Planta": 2, "Hada": 2, "Veneno": 0.5, "Tierra": 0.5, "Roca": 0.5, "Fantasma": 0.5, "Acero": 0},
    "Tierra": {"Fuego": 2, "Eléctrico": 2, "Veneno": 2, "Roca": 2, "Acero": 2, "Planta": 0.5, "Bicho": 0.5, "Volador": 0},
    "Volador": {"Planta": 2, "Lucha": 2, "Bicho": 2, "Eléctrico": 0.5, "Roca": 0.5, "Acero": 0.5},
    "Psíquico": {"Lucha": 2, "Veneno": 2, "Psíquico": 0.5, "Acero": 0.5, "Siniestro": 0},
    "Bicho": {"Planta": 2, "Psíquico": 2, "Siniestro": 2, "Fuego": 0.5, "Lucha": 0.5, "Veneno": 0.5, "Volador": 0.5, "Fantasma": 0.5, "Acero": 0.5, "Hada": 0.5},
    "Roca": {"Fuego": 2, "Hielo": 2, "Volador": 2, "Bicho": 2, "Lucha": 0.5, "Tierra": 0.5, "Acero": 0.5},
    "Fantasma": {"Psíquico": 2, "Fantasma": 2, "Siniestro": 0.5, "Normal": 0},
    "Dragón": {"Dragón": 2, "Acero": 0.5, "Hada": 0},
    "Siniestro": {"Psíquico": 2, "Fantasma": 2, "Lucha": 0.5, "Siniestro": 0.5, "Hada": 0.5},
    "Acero": {"Hielo": 2, "Roca": 2, "Hada": 2, "Fuego": 0.5, "Agua": 0.5, "Eléctrico": 0.5, "Acero": 0.5},
    "Hada": {"Lucha": 2, "Dragón": 2, "Siniestro": 2, "Fuego": 0.5, "Veneno": 0.5, "Acero": 0.5}
}

iconos = {
    "⚪ Normal": "Normal", "🔥 Fuego": "Fuego", "💧 Agua": "Agua",
    "🌿 Planta": "Planta", "⚡ Eléctrico": "Eléctrico", "❄️ Hielo": "Hielo",
    "🥊 Lucha": "Lucha", "☠️ Veneno": "Veneno", "🌍 Tierra": "Tierra",
    "🕊️ Volador": "Volador", "🔮 Psíquico": "Psíquico", "🐛 Bicho": "Bicho",
    "🪨 Roca": "Roca", "👻 Fantasma": "Fantasma", "🐉 Dragón": "Dragón",
    "🌑 Siniestro": "Siniestro", "⚙️ Acero": "Acero", "✨ Hada": "Hada"
}

tipo_a_icono = {v: k.split()[0] for k, v in iconos.items()}

# Configuración de página
st.set_page_config(page_title="Pokémon Type Calc", page_icon="🎮")
st.title("🎮 Calculadora de Tipos")

# Selección de tipos
col1, col2 = st.columns(2)
with col1:
    t1_display = st.selectbox("Tipo 1", list(iconos.keys()))
with col2:
    t2_display = st.selectbox("Tipo 2 (Opcional)", ["None"] + list(iconos.keys()))

tipo1 = iconos[t1_display]
tipo2 = iconos[t2_display] if t2_display != "None" else ""

# Cálculo
resultados = {}
for ataque in tabla:
    mult = 1
    if tipo1 in tabla[ataque]: mult *= tabla[ataque][tipo1]
    if tipo2 in tabla[ataque]: mult *= tabla[ataque][tipo2]
    resultados[ataque] = mult

# Mostrar resultados
st.subheader("Análisis de Debilidades")

def print_categoria(label, lista, color):
    if lista:
        st.markdown(f"**{label}**")
        cols = st.columns(3)
        for i, (t, m) in enumerate(lista):
            cols[i % 3].markdown(f"{color}[{tipo_a_icono[t]} {t}: x{m}]")

sup = [(t, m) for t, m in resultados.items() if m > 1]
poco = [(t, m) for t, m in resultados.items() if 0 < m < 1]
inm = [(t, m) for t, m in resultados.items() if m == 0]

print_categoria("🔥 SUPEREFICAZ", sorted(sup, key=lambda x: -x[1]), ":red")
print_categoria("🟢 POCO EFICAZ", sorted(poco, key=lambda x: x[1]), ":green")
print_categoria("⛔ INMUNE", inm, ":gray")