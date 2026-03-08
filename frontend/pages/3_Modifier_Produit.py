import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Modifier un produit")

try:
    response = requests.get(f"{BACKEND_URL}/products", timeout=10)
    response.raise_for_status()
    products = response.json()

    if not products:
        st.info("Aucun produit à modifier.")
    else:
        product_options = {
            f"{p['id']} - {p['name']}": p for p in products
        }

        selected_label = st.selectbox(
            "Choisir un produit",
            list(product_options.keys())
        )

        selected_product = product_options[selected_label]

        with st.form("edit_product_form"):
            name = st.text_input("Nom", value=selected_product["name"])
            category = st.text_input("Catégorie", value=selected_product["category"])
            quantity = st.number_input(
                "Quantité",
                min_value=0,
                step=1,
                value=int(selected_product["quantity"])
            )
            price = st.number_input(
                "Prix",
                min_value=0.0,
                step=0.1,
                value=float(selected_product["price"]),
                format="%.2f"
            )

            submitted = st.form_submit_button("Mettre à jour")

            if submitted:
                data = {
                    "name": name.strip(),
                    "category": category.strip(),
                    "quantity": int(quantity),
                    "price": float(price)
                }

                try:
                    update_response = requests.put(
                        f"{BACKEND_URL}/products/{selected_product['id']}",
                        json=data,
                        timeout=10
                    )

                    if update_response.status_code == 200:
                        st.success("Produit modifié avec succès")
                        st.json(update_response.json())
                    else:
                        st.error(f"Erreur API : {update_response.status_code}")
                        st.code(update_response.text)

                except requests.exceptions.RequestException as e:
                    st.error(f"Impossible de contacter l'API backend : {e}")

except requests.exceptions.RequestException as e:
    st.error(f"Impossible de charger les produits : {e}")