import streamlit as st
import pandas as pd
from dataset import names_list
from matcher import find_matches

st.set_page_config(page_title="Name Matching System", page_icon="🔍")

st.title("🔍 Name Matching System")
st.markdown("Enter a name to find the most similar matches from our database.")

# Input section
st.sidebar.header("Settings")
limit = st.sidebar.slider("Number of matches", min_value=1, max_value=20, value=5)

input_name = st.text_input("Enter a Name:", placeholder="e.g., Geeta")

if st.button("Find Matches") or input_name:
    if input_name:
        matches = find_matches(input_name, names_list, limit=limit)
        
        if matches:
            # Get the best match
            best_match = matches[0]
            st.success(f"Best Match: **{best_match[0]}** (Score: {best_match[1]:.2f})")
            
            # Prepare data for display
            results = []
            for name, score, _ in matches:
                results.append({"Name": name, "Similarity Score": f"{score:.2f}"})
            
            df = pd.DataFrame(results)
            
            st.subheader("Ranked Matches")
            st.table(df)
        else:
            st.warning("No matches found.")
    else:
        st.info("Please enter a name to start matching.")

st.markdown("---")
st.caption("Powered by RapidFuzz and Streamlit")
