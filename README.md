# FoodLoop Intelligence

### Perishability-Aware Surplus Food Allocation & Redistribution Optimizer

## 1. Project Overview

FoodLoop Intelligence is a food redistribution support system designed to connect surplus food donors with organizations that need food.

The system manages donor information, recipient requirements and surplus food inventory. It also provides geographical visualization of donor and recipient locations to support efficient food redistribution.

## 2. Project Objectives

- Manage food donors and recipient organizations.
- Maintain surplus food inventory.
- Store food quantities, categories and collection deadlines.
- Visualize donor and recipient locations on a map.
- Support efficient surplus food redistribution.
- Reduce food wastage and improve resource utilization.

## 3. Technologies Used

- Python
- SQLite
- Pandas
- Streamlit
- Folium
- Streamlit-Folium
- Plotly
- Google OR-Tools

## 4. Project Modules

1. Donor Management
2. Recipient Management
3. Surplus Food Inventory
4. Eligibility and Compatibility Analysis
5. Intelligent Food Allocation
6. Geospatial and Route Planning
7. Analytics and Impact Dashboard

## 5. Current Implementation

- Created SQLite database and tables.
- Implemented donor management.
- Implemented recipient management.
- Implemented surplus food inventory.
- Prepared synthetic datasets containing 10 donors, 10 recipients and 10 food records.
- Imported CSV datasets into SQLite.
- Developed an initial Streamlit dashboard.
- Visualized donor and recipient locations using Folium.
- Added basic input validation for donor names, recipient names, recipient capacity and food quantity.

## 6. Project Structure

```text
FoodLoop_Intelligence/
│
├── data/
│   ├── donors.csv
│   ├── recipients.csv
│   └── surplus_food.csv
│
├── database/
│   ├── db.py
│   └── foodloop.db
│
├── modules/
│   ├── donor_management.py
│   ├── recipient_management.py
│   └── inventory_management.py
│
├── utils/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the application

```bash
streamlit run app.py
```

## 8. Dataset Information

The current development version uses synthetic sample records for donors, recipients and surplus food.

The sample geographical data represents locations around Kochi and Ernakulam, Kerala.

## 9. Future Enhancements

- Food eligibility and compatibility analysis.
- Optimization-based food allocation using Google OR-Tools.
- Geographical distance calculation.
- Pickup route recommendations.
- Analytics and impact dashboard.
- Comprehensive application testing.

## 10. Team Members

- Swathi V – Team Lead
- Ajin P Thomas
- Jabez Mathews

---

**Project:** FoodLoop Intelligence  
**Development Approach:** Scrum
