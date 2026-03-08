import streamlit as st
import requests
import pandas as pd
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Liste des produits")

category_filter = st.text_input("Filtrer par catégorie")

try:
    url = f"{BACKEND_URL}/products"
    params = {}

    if category_filter.strip():
        params["category"] = category_filter.strip()

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    products = response.json()

    if products:
        df = pd.DataFrame(products)
        st.dataframe(df, use_container_width=True)

        st.subheader("Supprimer un produit")
        product_id = st.number_input("ID du produit à supprimer", min_value=1, step=1)

        if st.button("Supprimer"):
            delete_response = requests.delete(f"{BACKEND_URL}/products/{product_id}", timeout=10)
            if delete_response.status_code == 200:
                st.success("Produit supprimé avec succès")
            else:
                st.error(f"Erreur lors de la suppression : {delete_response.text}")
    else:
        st.info("Aucun produit trouvé.")

except requests.exceptions.RequestException as e:
    st.error(f"Impossible de contacter l'API backend : {e}")