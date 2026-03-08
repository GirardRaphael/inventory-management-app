import streamlit as st
import requests
import pandas as pd
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Dashboard Inventaire")

try:
    response = requests.get(f"{BACKEND_URL}/products", timeout=10)
    response.raise_for_status()
    products = response.json()

    if not products:
        st.info("Aucune donnée disponible.")
    else:
        df = pd.DataFrame(products)

        total_products = len(df)
        total_quantity = int(df["quantity"].sum())
        total_value = float((df["quantity"] * df["price"]).sum())

        col1, col2, col3 = st.columns(3)
        col1.metric("Nombre de produits", total_products)
        col2.metric("Quantité totale", total_quantity)
        col3.metric("Valeur totale ($)", f"{total_value:.2f}")

        st.subheader("Répartition par catégorie")
        category_counts = df.groupby("category")["id"].count().reset_index()
        category_counts.columns = ["Catégorie", "Nombre de produits"]
        st.dataframe(category_counts, use_container_width=True)

        st.subheader("Valeur de stock par produit")
        df["stock_value"] = df["quantity"] * df["price"]
        st.dataframe(
            df[["id", "name", "category", "quantity", "price", "stock_value"]],
            use_container_width=True
        )

except requests.exceptions.RequestException as e:
    st.error(f"Impossible de contacter l'API backend : {e}")