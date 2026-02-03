import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/generate_recipe"

st.set_page_config(page_title="ChefBot", page_icon="🍳")

st.title("🍳 Recipe ChefBot")
st.write("Enter your available ingredients, and I'll suggest a recipe!")

# Input
ingredients = st.text_input("Ingredients (e.g., Egg, Onions):")

if st.button("Get Recipe"):
    if ingredients:
        with st.spinner("Cooking up a recipe..."):
            try:
                response = requests.post(API_URL, json={"ingredients": ingredients})
                if response.status_code == 200:
                    data = response.json()
                    recipe_text = data.get("response", "No response found.")
                    st.success("Here is your recipe:")
                    st.markdown(recipe_text)
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the API. Is 'run_api.py' running?")
    else:
        st.warning("Please enter some ingredients.")

st.markdown("---")
st.info("Ensure the backend API is running locally on port 8000.")
