import streamlit as st
import time
import random

st.set_page_config(page_title="Apocalipsis Zombie", layout="wide")

# --- ESTADO ---
defaults = {
    "escena": "nombre",
    "vida": 100,
    "inventario": [],
    "paso": 0,
    "nombre": "",
    "karma": 0,
    "juan": False,
    "start_time": time.time()
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# --- TIMER ---
def input_con_tiempo(pregunta):
    tiempo_restante = 30 - int(time.time() - st.session_state.start_time)

    st.write(f"⏳ Tiempo restante: {max(tiempo_restante,0)} segundos")

    if tiempo_restante <= 0:
        st.warning("No respondiste a tiempo…")
        return None, True

    r = st.text_input(pregunta)
    return r, False

# --- UI ---
def barra():
    st.progress(max(st.session_state.vida,0)/200)
    st.write(f"❤️ {st.session_state.vida}")

def inv():
    st.write("🎒 Inventario:")
    for i in st.session_state.inventario:
        st.write("-", i)

def daño(arma):
    tabla = {"sin":15,"cuchillo":10,"pistola":5,"especial":2}
    st.session_state.vida -= tabla.get(arma,15)

# --- NOMBRE ---
def nombre():
    st.title("🧟 Apocalipsis Zombie")
    st.write("si sos el mas bonito de los bonitos, tenes bonus 😏")

    n = st.text_input("¿Cómo te llamás?")

    if st.button("Comenzar"):
        n = n.lower()
        st.session_state.nombre = n

        if "bonito" in n:
            st.session_state.vida = 120

        if any(x in n for x in ["juan","jota","jp"]):
            st.session_state.vida = 200
            st.session_state.juan = True
            st.session_state.inventario.append("arma especial")

        st.session_state.escena = "juego"

# --- JUEGO ---
def juego():

    if st.session_state.vida <= 0:
        st.session_state.escena = "muerte"
        return

    barra()
    inv()

    paso = st.session_state.paso

    # RESET TIMER POR PANTALLA
    st.session_state.start_time = time.time()

    # 0
    if paso == 0:
        st.write("La nevada empieza. No es nieve.")

        if st.session_state.juan:
            st.info("💖 Algo en el aire te reconoce… como si este mundo te quisiera.")

        if st.button("Continuar"):
            st.session_state.paso += 1

    # 1
    elif paso == 1:
        st.write("Caminás por Buenos Aires… como en El Eternauta.")

        if st.session_state.juan:
            st.info("💖 Sentís que ya viviste esto… pero con alguien más.")

        if st.button("Seguir"):
            st.session_state.paso += 1

    # 2 ITEM
    elif paso == 2:
        item = random.choice(["Fruta del Diablo","Flor de fuego","Llave"])
        st.write(f"Encontrás: {item}")

        if st.session_state.juan:
            st.info("💖 Este objeto parece haberte estado esperando.")

        if st.button("Guardar"):
            if len(st.session_state.inventario) < 3:
                st.session_state.inventario.append(item)
            st.session_state.paso += 1

    # 3 PUZZLE
    elif paso == 3:
        r, timeout = input_con_tiempo("¿Qué pesa más, hierro o plumas?")

        if timeout:
            st.error("Incorrecto.")
            st.session_state.vida -= 25
            st.session_state.paso += 1

        elif r:
            if "igual" in r.lower():
                st.success("Correcto")
                st.session_state.karma += 1
            else:
                st.error("Incorrecto.")
                st.session_state.vida -= 25
                st.session_state.karma -= 1

            st.session_state.paso += 1

    # 4 ZOMBIE
    elif paso == 4:
        st.write("Un zombie aparece 🧟")

        arma = st.selectbox("Elegí arma", ["sin"] + st.session_state.inventario)

        if st.button("Atacar"):
            daño(arma)

            if st.session_state.juan and arma == "arma especial":
                st.success("💖 Tu arma responde a vos… como si te protegiera.")

            st.session_state.paso += 1

    # 5 DECISIÓN
    elif paso == 5:
        st.write("Alguien grita… pero también hay refugio.")

        if st.button("Ayudar"):
            st.session_state.karma += 2
            st.session_state.vida -= 10

            if st.session_state.juan:
                st.success("💖 Elegís ayudar… como siempre.")

        if st.button("Ignorar"):
            st.session_state.karma -= 2

        st.session_state.paso += 1

    # 6 TRIVIA
    elif paso == 6:
        r, timeout = input_con_tiempo("¿Quién es el villano de Mario?")

        if timeout:
            st.error("Incorrecto.")
            st.session_state.vida -= 25
            st.session_state.paso += 1

        elif r:
            if "bowser" in r.lower():
                st.success("Correcto")
                st.session_state.karma += 1
            else:
                st.error("Incorrecto.")
                st.session_state.vida -= 25
                st.session_state.karma -= 1

            st.session_state.paso += 1

    # 7 FILOSOFÍA
    elif paso == 7:
        r, timeout = input_con_tiempo("¿Hacer lo correcto aunque te destruya? (si/no)")

        if timeout:
            st.session_state.vida -= 25
            st.session_state.paso += 1

        elif r:
            if "si" in r.lower():
                st.session_state.karma += 1
            else:
                st.session_state.karma -= 1

            st.session_state.paso += 1

    # 8 FINAL
    elif paso == 8:

        if st.session_state.juan:
            st.title("💖 Final Secreto")
            st.write("""
            La encontrás.

            Ariadna.

            Está viva.

            Te mira… y sonríe.

            Como si supiera que siempre ibas a llegar.

            Y en ese momento, el mundo deja de ser hostil.

            Porque ustedes dos…
            ya ganaron.
            """)
            return

        if st.session_state.karma >= 2:
            st.title("👑 Final Bueno")
            st.write("Salvas a la princesa Ariadna. Se casan.")
        else:
            st.title("💀 Final Trágico")
            st.write("Llegás tarde. No pudiste salvarla.")

# --- MUERTE ---
def muerte():
    st.title("💀 Fin")
    st.write("Moriste en el intento.")

# --- ROUTER ---
if st.session_state.escena == "nombre":
    nombre()
elif st.session_state.escena == "juego":
    juego()
elif st.session_state.escena == "muerte":
    muerte()
