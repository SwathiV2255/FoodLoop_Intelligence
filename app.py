
import streamlit as st
import pandas as pd
from database.db import get_connection
import folium
from streamlit_folium import st_folium

# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="FoodLoop Intelligence",
    page_icon="🍱",
    layout="wide"
)

# --------------------------------------------------
# 2. Main Title and Description
# --------------------------------------------------

st.title("🍱 FoodLoop Intelligence")

st.subheader(
    "Perishability-Aware Surplus Food Allocation & Redistribution Optimizer"
)

st.write(
    "A platform to manage surplus food, connect donors with recipients, "
    "and support efficient food redistribution."
)

# --------------------------------------------------
# 3. Fetch Records from SQLite Database
# --------------------------------------------------

conn = get_connection()

donors = pd.read_sql_query(
    "SELECT * FROM donors", conn
)

recipients = pd.read_sql_query(
    "SELECT * FROM recipients", conn
)

food = pd.read_sql_query(
    "SELECT * FROM surplus_food", conn
)

conn.close()

# --------------------------------------------------
# 4. Dashboard Metrics
# --------------------------------------------------

st.header("Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Donors", len(donors))
col2.metric("Total Recipients", len(recipients))
col3.metric("Surplus Food Records", len(food))

# --------------------------------------------------
# 5. Registered Donors
# --------------------------------------------------

st.header("Registered Donors")

st.dataframe(
    donors,
    use_container_width=True
)

# --------------------------------------------------
# 6. Registered Recipients
# --------------------------------------------------

st.header("Registered Recipients")

st.dataframe(
    recipients,
    use_container_width=True
)

# --------------------------------------------------
# 7. Surplus Food Inventory
# --------------------------------------------------

st.header("Surplus Food Inventory")

st.dataframe(
    food,
    use_container_width=True
)

# --------------------------------------------------
# 8. Geographical Map
# --------------------------------------------------

st.header("Donor and Recipient Locations")

# Create map centered around Kochi
food_map = folium.Map(
    location=[9.98, 76.30],
    zoom_start=11
)

# Create separate marker layers
donor_layer = folium.FeatureGroup(
    name="Donors (Blue)",
    show=True
)

recipient_layer = folium.FeatureGroup(
    name="Recipients (Green)",
    show=True
)

# --------------------------------------------------
# 9. Add Donor Markers (Blue)
# --------------------------------------------------

for _, donor in donors.iterrows():

    latitude = donor["latitude"]
    longitude = donor["longitude"]

    # Check for missing coordinates
    if pd.notna(latitude) and pd.notna(longitude):

        folium.Marker(
            location=[latitude, longitude],
            popup=f"Donor: {donor['donor_name']}",
            tooltip=donor["donor_name"],
            icon=folium.Icon(
                color="blue",
                icon="home",
                prefix="glyphicon"
            )
        ).add_to(donor_layer)

# --------------------------------------------------
# 10. Add Recipient Markers (Green)
# --------------------------------------------------

for _, recipient in recipients.iterrows():

    latitude = recipient["latitude"]
    longitude = recipient["longitude"]

    # Check for missing coordinates
    if pd.notna(latitude) and pd.notna(longitude):

        folium.Marker(
            location=[latitude, longitude],
            popup=f"Recipient: {recipient['recipient_name']}",
            tooltip=recipient["recipient_name"],
            icon=folium.Icon(
                color="green",
                icon="info-sign",
                prefix="glyphicon"
            )
        ).add_to(recipient_layer)

# --------------------------------------------------
# 11. Add Layers to Map
# --------------------------------------------------

donor_layer.add_to(food_map)
recipient_layer.add_to(food_map)

# Add layer selection control
folium.LayerControl(
    position="topright",
    collapsed=False
).add_to(food_map)

# --------------------------------------------------
# 12. Display Map in Streamlit
# --------------------------------------------------

st_folium(
    food_map,
    width=1000,
    height=550
)

# --------------------------------------------------
# End of FoodLoop Dashboard
# --------------------------------------------------
