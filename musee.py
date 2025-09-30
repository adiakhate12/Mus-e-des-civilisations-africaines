import streamlit as st

# ---- CONFIG ----
st.set_page_config(page_title="Musée des Civilisations Noires", page_icon="🏛️", layout="wide")

# ---- HEADER ----
st.title("🏛️ Musée des Civilisations Noires - Prototype Digital")
st.markdown("Une expérience interactive et inclusive autour des œuvres du musée.")

# ---- MENU ----
menu = st.sidebar.radio("Navigation", ["Accueil", "Scanner une œuvre", "Bibliothèque", "Paramètres"])

# ---- ACCUEIL ----
if menu == "Accueil":
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/0/0f/Mus%C3%A9e_des_Civilisations_Noires_Dakar.jpg/640px-Mus%C3%A9e_des_Civilisations_Noires_Dakar.jpg",
             caption="Musée des Civilisations Noires - Dakar")
    st.write("Bienvenue dans le prototype digital du Musée.")
    st.write("Explorez les œuvres en scannant un QR code ou en parcourant la bibliothèque en ligne.")

# ---- SCANNER UNE OEUVRE ----
elif menu == "Scanner une œuvre":
    qr_code = st.text_input("📷 Entrez l’ID de l’œuvre (ex: M001) :")
    if qr_code:
        st.subheader(f"Œuvre {qr_code}")
        st.image("https://upload.wikimedia.org/wikipedia/commons/2/23/Masques_africains.jpg",
                 caption="Masque Africain")
        st.write("**Description (FR):** Masque traditionnel utilisé lors de cérémonies.")
        st.write("**Description (EN):** Traditional mask used in ceremonies.")
        st.write("**Description (Wolof):** Mask bu jëm kanam ci ceremony yi.")
        st.audio("https://upload.wikimedia.org/wikipedia/commons/8/89/Example.ogg")

# ---- BIBLIOTHÈQUE ----
elif menu == "Bibliothèque":
    st.subheader("📚 Bibliothèque numérique")
    œuvres = {
        "M001": "Masque Africain",
        "M002": "Statue en bois",
        "M003": "Tissu traditionnel"
    }
    for id, nom in œuvres.items():
        st.write(f"**{id}** - {nom}")

# ---- PARAMÈTRES ----
elif menu == "Paramètres":
    langue = st.radio("🌍 Choisissez la langue :", ["Français", "Anglais", "Wolof"])
    st.success(f"Langue sélectionnée : {langue}")
    audio = st.checkbox("🔊 Activer l’audio-description")
    if audio:
        st.info("L’audio-description sera activée pour chaque œuvre.")
