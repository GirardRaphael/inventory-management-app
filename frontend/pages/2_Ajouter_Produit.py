import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Ajouter un produit")

with st.form("product_form_unique"):
    name = st.text_input("Nom")
    category = st.text_input("Catégorie")
    quantity = st.number_input("Quantité", min_value=0, step=1)
    price = st.number_input("Prix", min_value=0.0, step=0.1, format="%.2f")

    submitted = st.form_submit_button("Ajouter")

    if submitted:
        if not name.strip():
            st.error("Le nom est obligatoire.")
        elif not category.strip():
            st.error("La catégorie est obligatoire.")
        else:
            data = {
                "name": name.strip(),
                "category": category.strip(),
                "quantity": int(quantity),
                "price": float(price)
            }

            try:
                response = requests.post(
                    f"{BACKEND_URL}/products",
                    json=data,
                    timeout=10
                )

                if response.status_code == 201:
                    st.success("Produit ajouté avec succès")
                    st.json(response.json())
                else:
                    st.error(f"Erreur API : {response.status_code}")
                    st.code(response.text)

            except requests.exceptions.RequestException as e:
                st.error(f"Impossible de contacter l'API backend : {e}")