import streamlit as st
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt

st.title("World Map Country Quiz")

# Load Map
@st.cache_data
def get_world_map():
    url = "https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip"
    return gpd.read_file(url)

world = get_world_map()

# File Uploader for CSV
uploaded_file = st.file_uploader("Upload CSV with countries in Column B", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    countries = df.iloc[:, 1].dropna().unique().tolist()

    if 'index' not in st.session_state:
        st.session_state.index = 0

    current_country = countries[st.session_state.index]

    # Plot Map
    fig, ax = plt.subplots(figsize=(10, 5))
    world.plot(ax=ax, color='lightgray', edgecolor='white')
    target_geo = world[world['NAME'].str.lower() == current_country.lower()]
    if not target_geo.empty:
        target_geo.plot(ax=ax, color='red', edgecolor='black')
    ax.set_axis_off()
    st.pyplot(fig)

    # User Input
    guess = st.text_input("Identify the country in red:")
    if st.button("Submit Answer"):
        if guess.strip().lower() == current_country.strip().lower():
            st.success("Correct!")
        else:
            st.error(f"Incorrect. It was {current_country}.")