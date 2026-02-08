# 🏡 Airbnb Data Analysis & Visualization Dashboard

An interactive Streamlit web application for exploring, analyzing, and visualizing Airbnb listing data across countries using filters, charts, and geospatial maps.

This project focuses on EDA (Exploratory Data Analysis) with price, availability, location, and host-level insights presented through an intuitive dashboard.


# 🚀 Features

📊 Price Analysis

Price comparison by country, property type, and room type
Host response time vs price insights
Bed type vs accommodation statistics

📅 Availability Analysis

Availability for 30, 60, 90, and 365 days
Sunburst visualizations by room type and bed type
Host response time vs availability

📍 Location Analysis

Price segmentation (Low / Mid / High)
Correlation analysis on numeric features
Market-level comparisons

🌍 Geospatial Visualization

Interactive map using latitude & longitude
Price-based color coding
Accommodation-based size scaling

🏆 Top Charts

Top neighborhoods by total & average price
Top expensive listings by room type

📂 CSV Upload Support

Uses Airbnb.csv by default
Allows manual CSV upload via UI


# 🛠 Tech Stack

Python
Streamlit
Pandas
Plotly (Express & Graph Objects)
Streamlit Option Menu
PIL


# 📁 Project Structure

├── airbnb_app.py        # Main Streamlit application
├── Airbnb.csv           # Dataset (or upload via UI)
├── airbnb.ipynb         # Notebook for analysis (optional)
├── images/              # App images (optional)
└── README.md


# 🔄 Application Workflow

Load CSV → Data Cleaning → Filtering → Visualization → Insights


# 📌 Use Cases

Exploratory Data Analysis (EDA)
Data Visualization Portfolio Project
Streamlit Dashboard Practice
Real-world Airbnb market insights
Geo-spatial data visualization



# 🏗 Architecture Diagram (Logical View)


┌──────────────┐
│   Airbnb.csv │
│ (User Upload │
│  or Default) │
└──────┬───────┘
       │
       ▼
┌────────────────────┐
│  Data Loading Layer │
│  - Pandas           │
│  - CSV Parsing      │
└──────┬─────────────┘
       │
       ▼
┌────────────────────┐
│ Data Cleaning & EDA │
│ - Type Conversion   │
│ - Missing Values    │
│ - Feature Selection │
└──────┬─────────────┘
       │
       ▼
┌────────────────────┐
│ Business Logic      │
│ - Price Bucketing   │
│ - Availability Calc│
│ - Aggregations      │
│ - Filtering Logic   │
└──────┬─────────────┘
       │
       ▼
┌────────────────────┐
│ Visualization Layer │
│ - Plotly Charts     │
│ - Maps (Lat/Long)   │
│ - Sunburst / Bar    │
│ - Correlation Heat  │
└──────┬─────────────┘
       │
       ▼
┌────────────────────┐
│ Streamlit UI Layer  │
│ - Sidebar Filters   │
│ - Tabs & Menus      │
│ - Interactive Views │
└────────────────────┘



# 🔄 Application Flow Diagram (Execution Flow)


Start App
   │
   ▼
Load Streamlit UI
   │
   ▼
Load Airbnb Dataset
   │
   ├── Default CSV
   └── User Uploaded CSV
   │
   ▼
Data Preprocessing
   │
   ├── Numeric Conversions
   ├── Null Handling
   └── Column Selection
   │
   ▼
User Applies Filters
   │
   ├── Country
   ├── Room Type
   ├── Property Type
   ├── Price Range
   └── Availability
   │
   ▼
Dynamic Data Aggregation
   │
   ├── GroupBy
   ├── Mean / Sum
   └── Segmentation
   │
   ▼
Chart & Map Generation
   │
   ├── Price Charts
   ├── Availability Charts
   ├── Geo Map
   └── Top Listings
   │
   ▼
Render Results in Streamlit


# 👤 Author

Venkatesan M




