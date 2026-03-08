import streamlit as st

st.set_page_config(
    page_title="Gestion d'inventaire",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Application de gestion d'inventaire")
st.markdown("""
Bienvenue dans l'application de gestion d'inventaire.

Utilise le menu de gauche pour :
- afficher les produits
- ajouter un produit
- modifier un produit
- consulter le dashboard
""")