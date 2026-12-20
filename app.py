
import streamlit as st
import pandas as pd
import folium

from streamlit_folium import st_folium
from database.db import get_connection

from modules.eligibility import check_eligibility
from modules.distance_calculation import calculate_distance
from modules.allocation import optimize_allocation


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
    "and support efficient food redistribution using intelligent allocation."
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

# Fetch food records along with donor coordinates
food_with_donors = pd.read_sql_query(
    """
    SELECT
        f.*,
        d.latitude AS donor_latitude,
        d.longitude AS donor_longitude,
        d.donor_name
    FROM surplus_food f
    JOIN donors d ON f.donor_id = d.donor_id
    """,
    conn
)

conn.close()


# --------------------------------------------------
# 4. Project Overview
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
# 8. Food Eligibility Analysis
# --------------------------------------------------

st.header("Food Eligibility Analysis")

st.write(
    "Checking food availability, category compatibility, "
    "recipient capacity and collection deadlines."
)

food_records = food_with_donors.to_dict("records")
recipient_records = recipients.to_dict("records")

eligibility_results = []

for food_item in food_records:

    for recipient in recipient_records:

        result = check_eligibility(
            food_item,
            recipient
        )

        distance = None

        coordinates_available = all(
            pd.notna(value)
            for value in [
                food_item.get("donor_latitude"),
                food_item.get("donor_longitude"),
                recipient.get("latitude"),
                recipient.get("longitude")
            ]
        )

        if coordinates_available:

            distance = calculate_distance(
                float(food_item["donor_latitude"]),
                float(food_item["donor_longitude"]),
                float(recipient["latitude"]),
                float(recipient["longitude"])
            )

        eligibility_results.append({
            "Food": food_item["food_name"],
            "Recipient": recipient["recipient_name"],
            "Food Category": food_item["category"],
            "Required Category": recipient["required_category"],
            "Quantity (kg)": food_item["quantity_kg"],
            "Recipient Capacity (kg)": recipient["capacity_kg"],
            "Eligible": "Yes" if result["eligible"] else "No",
            "Reason": (
                "Eligible"
                if result["eligible"]
                else ", ".join(result["reasons"])
            ),
            "Distance (km)": distance
        })


eligibility_df = pd.DataFrame(eligibility_results)

if not eligibility_df.empty:

    eligible_count = (
        eligibility_df["Eligible"] == "Yes"
    ).sum()

    ineligible_count = (
        eligibility_df["Eligible"] == "No"
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric(
        "Eligible Matches",
        int(eligible_count)
    )

    col2.metric(
        "Ineligible Matches",
        int(ineligible_count)
    )

    st.dataframe(
        eligibility_df,
        use_container_width=True
    )

else:

    st.info(
        "No food-recipient combinations available for analysis."
    )


# --------------------------------------------------
# 9. Intelligent Food Allocation using OR-Tools
# --------------------------------------------------

st.header("Intelligent Food Allocation")

st.write(
    "Google OR-Tools is used to maximize allocated food quantity "
    "and minimize the total geographical distance."
)

allocation_result = optimize_allocation(
    food_records,
    recipient_records
)

allocations = allocation_result["allocations"]

if allocations:

    st.success(
        "Food allocation optimization completed successfully!"
    )

    allocation_df = pd.DataFrame(allocations)

    allocation_df.columns = [
        "Food Name",
        "Quantity (kg)",
        "Recipient",
        "Distance (km)"
    ]

    st.subheader("Optimized Allocation Results")

    st.dataframe(
        allocation_df,
        use_container_width=True
    )

else:

    st.warning(
        "No food items are currently eligible for allocation. "
        "Please check food availability and collection deadlines."
    )


# --------------------------------------------------
# 10. Allocation Summary and Food Status Analysis
# --------------------------------------------------

st.header("Allocation Summary")

# Convert quantity column to numeric
food_status_df = food.copy()

food_status_df["quantity_kg"] = pd.to_numeric(
    food_status_df["quantity_kg"],
    errors="coerce"
).fillna(0)

total_inventory = food_status_df["quantity_kg"].sum()

total_allocated = allocation_result["total_allocated_kg"]

# Get IDs of unallocated food
unallocated_ids = {
    item["food_id"]
    for item in allocation_result["unallocated_food"]
}

# Convert collection deadlines into datetime
food_status_df["parsed_deadline"] = pd.to_datetime(
    food_status_df["collection_deadline"],
    errors="coerce"
)

current_time = pd.Timestamp.now()

# Identify expired food
expired_mask = (
    food_status_df["parsed_deadline"].notna()
    & (food_status_df["parsed_deadline"] <= current_time)
)

# Identify invalid or missing deadlines
invalid_deadline_mask = (
    food_status_df["parsed_deadline"].isna()
)

# Identify currently valid and available food
valid_mask = (
    (food_status_df["food_status"] == "Available")
    & (food_status_df["parsed_deadline"] > current_time)
)

# Identify valid food that was not allocated
valid_unallocated_mask = (
    valid_mask
    & food_status_df["food_id"].isin(unallocated_ids)
)

# Calculate quantities
expired_quantity = food_status_df.loc[
    expired_mask, "quantity_kg"
].sum()

valid_unallocated_quantity = food_status_df.loc[
    valid_unallocated_mask, "quantity_kg"
].sum()

invalid_deadline_quantity = food_status_df.loc[
    invalid_deadline_mask, "quantity_kg"
].sum()

# Calculate allocation percentage
allocation_percentage = (
    (total_allocated / total_inventory) * 100
    if total_inventory > 0
    else 0
)

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Food",
    f"{total_inventory:.2f} kg"
)

col2.metric(
    "Allocated Food",
    f"{total_allocated:.2f} kg"
)

col3.metric(
    "Expired Food",
    f"{expired_quantity:.2f} kg"
)

col4.metric(
    "Allocation Rate",
    f"{allocation_percentage:.2f}%"
)

# Allocation progress bar
st.progress(
    min(max(allocation_percentage / 100, 0), 1)
)

st.write(
    f"Total allocation distance: "
    f"{allocation_result['total_distance_km']:.2f} km"
)


# --------------------------------------------------
# 11. Expired and Unallocated Food Details
# --------------------------------------------------

st.header("Food Status Details")

tab1, tab2, tab3 = st.tabs([
    "Expired Food",
    "Valid but Unallocated",
    "Invalid Deadline"
])

display_columns = [
    "food_name",
    "category",
    "quantity_kg",
    "collection_deadline",
    "food_status"
]


# Tab 1: Expired Food
with tab1:

    st.metric(
        "Expired Quantity",
        f"{expired_quantity:.2f} kg"
    )

    expired_food = food_status_df[
        expired_mask
    ]

    if not expired_food.empty:

        st.dataframe(
            expired_food[display_columns],
            use_container_width=True
        )

    else:

        st.success(
            "No expired food records."
        )


# Tab 2: Valid but Unallocated Food
with tab2:

    st.metric(
        "Valid but Unallocated Quantity",
        f"{valid_unallocated_quantity:.2f} kg"
    )

    valid_unallocated_food = food_status_df[
        valid_unallocated_mask
    ]

    if not valid_unallocated_food.empty:

        st.dataframe(
            valid_unallocated_food[display_columns],
            use_container_width=True
        )

    else:

        st.info(
            "No valid but unallocated food records."
        )


# Tab 3: Invalid Deadline
with tab3:

    st.metric(
        "Invalid Deadline Quantity",
        f"{invalid_deadline_quantity:.2f} kg"
    )

    invalid_food = food_status_df[
        invalid_deadline_mask
    ]

    if not invalid_food.empty:

        st.dataframe(
            invalid_food[display_columns],
            use_container_width=True
        )

    else:

        st.success(
            "All food deadlines have valid date formats."
        )


# --------------------------------------------------
# 12. Geographical Distance Analysis
# --------------------------------------------------

st.header("Geographical Distance Analysis")

if allocations:

    distance_df = pd.DataFrame(allocations)

    distance_df = distance_df[
        [
            "food_name",
            "recipient_name",
            "distance_km"
        ]
    ]

    distance_df.columns = [
        "Food",
        "Recipient",
        "Distance (km)"
    ]

    st.dataframe(
        distance_df,
        use_container_width=True
    )

else:

    st.info(
        "Distance results will appear when eligible food "
        "items are available for allocation."
    )


# --------------------------------------------------
# 13. Geographical Map
# --------------------------------------------------

st.header("Donor and Recipient Locations")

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


# Add donor markers
for _, donor in donors.iterrows():

    latitude = donor["latitude"]
    longitude = donor["longitude"]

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


# Add recipient markers
for _, recipient in recipients.iterrows():

    latitude = recipient["latitude"]
    longitude = recipient["longitude"]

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


# Add layers to map
donor_layer.add_to(food_map)
recipient_layer.add_to(food_map)

# Add layer selection control
folium.LayerControl(
    position="topright",
    collapsed=False
).add_to(food_map)


# Display map in Streamlit
st_folium(
    food_map,
    width=1000,
    height=550
)


# --------------------------------------------------
# End of FoodLoop Intelligence Dashboard
# --------------------------------------------------
