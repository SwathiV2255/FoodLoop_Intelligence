
import streamlit as st
import pandas as pd
from database.db import get_connection
import folium
from streamlit_folium import st_folium

# Page configuration
st.set_page_config(
    page_title="FoodLoop Intelligence",
    page_icon="🍱",
    layout="wide"
)

# Main title
st.title("🍱 FoodLoop Intelligence")
st.subheader("Perishability-Aware Surplus Food Allocation & Redistribution Optimizer")

st.write(
    "A platform to manage surplus food, connect donors with recipients, "
    "and support efficient food redistribution."
)

# Fetch database records
conn = get_connection()

donors = pd.read_sql_query("SELECT * FROM donors", conn)
recipients = pd.read_sql_query("SELECT * FROM recipients", conn)
food = pd.read_sql_query("SELECT * FROM surplus_food", conn)

conn.close()

# Dashboard metrics
st.header("Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Donors", len(donors))
col2.metric("Total Recipients", len(recipients))
col3.metric("Surplus Food Records", len(food))

# Donor details
st.header("Registered Donors")
st.dataframe(donors, use_container_width=True)

# Recipient details
st.header("Registered Recipients")
st.dataframe(recipients, use_container_width=True)

# Food inventory
st.header("Surplus Food Inventory")
st.dataframe(food, use_container_width=True)

# Geographical Map
st.header("Donor and Recipient Locations")

# Create a map centered around Kochi
food_map = folium.Map(
    location=[9.98, 76.30],
    zoom_start=11
)

# Add donor locations (Blue markers)
for _, donor in donors.iterrows():
    folium.Marker(
        location=[donor["latitude"], donor["longitude"]],
        popup=f"Donor: {donor['donor_name']}",
        tooltip=donor["donor_name"],
        icon=folium.Icon(color="blue", icon="home")
    ).add_to(food_map)

# Add recipient locations (Green markers)
for _, recipient in recipients.iterrows():
    folium.Marker(
        location=[recipient["latitude"], recipient["longitude"]],
        popup=f"Recipient: {recipient['recipient_name']}",
        tooltip=recipient["recipient_name"],
        icon=folium.Icon(color="green", icon="info-sign")
    ).add_to(food_map)

# Display map in Streamlit
st_folium(food_map, width=1000, height=550)

