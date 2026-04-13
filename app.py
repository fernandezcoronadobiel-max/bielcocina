import streamlit as st

# 📌 BASE DE DADES DE RECEPTES
recetas = [
    # 🔵 RECEPTES CURTES
    {
        "nombre": "Tortilla francesa",
        "tiempo": 10,
        "ingredientes": ["2 huevos", "sal", "aceite"],
        "pasos": [
            "Bate los huevos.",
            "Calienta aceite en una sartén.",
            "Vierte los huevos y cocina 2-3 minutos."
        ]
    },

    {
        "nombre": "Pasta con tomate",
        "tiempo": 15,
        "ingredientes": ["pasta", "salsa de tomate", "sal", "aceite"],
        "pasos": [
            "Hierve la pasta 10 minutos.",
            "Calienta la salsa.",
            "Mezcla todo y sirve."
        ]
    },

    {
        "nombre": "Arroz con verduras",
        "tiempo": 20,
        "ingredientes": ["arroz", "verduras", "aceite", "sal"],
        "pasos": [
            "Saltea las verduras.",
            "Añade el arroz y agua.",
            "Cocina 15 minutos."
        ]
    },

    {
        "nombre": "Sándwich mixto",
        "tiempo": 30,
        "ingredientes": ["pan", "jamón", "queso", "mantequilla"],
        "pasos": [
            "Unta mantequilla en el pan.",
            "Añade jamón y queso.",
            "Tuesta el sándwich 3-4 minutos."
        ]
    },

    # 🔵 RECEPTES LLARGUES
    {
        "nombre": "Lasaña rápida casera",
        "tiempo": 75,
        "ingredientes": [
            "Placas de lasaña",
            "Carne picada",
            "Tomate frito",
            "Cebolla",
            "Queso rallado",
            "Bechamel",
            "Aceite",
            "Sal"
        ],
        "pasos": [
            "Sofríe la cebolla y añade la carne.",
            "Agrega el tomate y cocina 10 minutos.",
            "Monta capas de pasta, carne y bechamel.",
            "Cubre con queso.",
            "Hornea 45 minutos a 180°C."
        ]
    },

    {
        "nombre": "Estofado de ternera",
        "tiempo": 90,
        "ingredientes": [
            "Carne de ternera",
            "Patatas",
            "Zanahoria",
            "Cebolla",
            "Caldo",
            "Aceite",
            "Sal",
            "Pimienta"
        ],
        "pasos": [
            "Dora la carne.",
            "Añade verduras troceadas.",
            "Cubre con caldo.",
            "Cocina a fuego lento 1 hora.",
            "Añade patatas y cocina 30 minutos más."
        ]
    },

    {
        "nombre": "Canelones caseros",
        "tiempo": 105,
        "ingredientes": [
            "Placas de canelón",
            "Carne picada",
            "Tomate",
            "Cebolla",
            "Bechamel",
            "Queso rallado",
            "Aceite",
            "Sal"
        ],
        "pasos": [
            "Cuece las placas de canelón.",
            "Prepara el relleno con carne y tomate.",
            "Rellena los canelones.",
            "Cubre con bechamel y queso.",
            "Hornea 30 minutos a 180°C."
        ]
    },

    {
        "nombre": "Pollastre al forn amb patates",
        "tiempo": 120,
        "ingredientes": [
            "1 pollastre sencer",
            "4 patates",
            "1 ceba",
            "4 grans d'all",
            "Oli d'oliva",
            "Sal",
            "Pebre",
            "Romaní"
        ],
        "pasos": [
            "Preescalfa el forn a 180°C.",
            "Talla les patates i la ceba.",
            "Posa-les en una safata.",
            "Unta el pollastre amb oli i espècies.",
            "Col·loca'l sobre les patates.",
            "Enforna 1h 45 min.",
            "Puixa a 200°C els últims 15 min."
        ]
    }
]

# 🔍 FUNCIONS
def buscar_receta_exacta(tiempo_disponible):
    for r in recetas:
        if r["tiempo"] == tiempo_disponible:
            return r
    return None

# 🖥️ INTERFÍCIE STREAMLIT
st.title("🍳 IA de Receptes per Temps")
st.write("Introdueix el temps exacte que tens per cuinar:")

tiempo = st.number_input("Minuts:", min_value=1, max_value=300, step=1)

if st.button("Buscar recepta"):
    receta = buscar_receta_exacta(tiempo)

    if receta is None:
        st.error("No hi ha cap recepta amb aquest temps exacte.")
    else:
        st.subheader(receta["nombre"])
        st.write(f"⏱️ Temps: {receta['tiempo']} minuts")

        st.write("### Ingredients:")
        for ing in receta["ingredientes"]:
            st.write(f"- {ing}")

        st.write("### Passos:")
        for i, paso in enumerate(receta["pasos"], 1):
            st.write(f"{i}. {paso}")
