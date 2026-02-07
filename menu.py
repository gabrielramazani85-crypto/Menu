import streamlit as st

# Titre
st.title("Menu interactif")

# Affichage du menu avec des boutons
choix = st.radio(
    "Fais ton choix :",
    ["Plat principal", "Dessert", "Boisson", "Quitter"]
)

if choix == "Plat principal":
    plat = st.text_input("Quel plat principal veux-tu ?")
    if plat:
        st.success(f"Tu as choisi : {plat}")

elif choix == "Dessert":
    dessert = st.text_input("Quel dessert veux-tu ?")
    if dessert:
        st.success(f"Tu as choisi : {dessert}")

elif choix == "Boisson":
    boisson = st.text_input("Quelle boisson veux-tu ?")
    if boisson:
        st.success(f"Tu as choisi : {boisson}")

elif choix == "Quitter":
    st.info("Merci et à bientôt !")