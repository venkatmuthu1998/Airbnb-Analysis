import os
import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image

# -----------------------------
# Streamlit Airbnb Analysis App
# Single, clean, modular file
# - Loads file once (cached)
# - Provides file upload fallback
# - Reusable filter helpers and plot functions
# - Tabs split into functions for readability
# -----------------------------

st.set_page_config(page_title="Airbnb Data Analysis", layout="wide")

# -----------------------------
# Utility / Data Loading
# -----------------------------
@st.cache_data
def load_data(path: str = None):
    """Load Airbnb CSV. If path is None, return None and rely on uploader."""
    if path is None:
        return None
    # allow both relative and absolute paths
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    return df


def try_cast_numeric_cols(df: pd.DataFrame):
    # Ensure common numeric columns are numeric where appropriate
    numeric_cols = [
        'price','cleaning_fee','extra_people','accommodates','bedrooms','beds',
        'availability_30','availability_60','availability_90','availability_365',
        'latitude','longitude','number_of_reviews','minimum_nights','maximum_nights'
    ]
    for c in numeric_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors='coerce')
    return df


# Single global data variable (loaded once)
DEFAULT_PATH = "Airbnb.csv"  # place the CSV next to this script or use uploader

# Load from default path if present
_df = load_data(DEFAULT_PATH)

# -----------------------------
# Reusable helpers
# -----------------------------

def filter_df(df: pd.DataFrame, country=None, property_type=None, room_type=None):
    if country:
        df = df[df['country'] == country]
    if property_type:
        df = df[df['property_type'] == property_type]
    if room_type:
        df = df[df['room_type'] == room_type]
    return df.reset_index(drop=True)


def safe_groupby_sum(df: pd.DataFrame, by, cols):
    res = df.groupby(by)[cols].sum(min_count=1)
    res = res.reset_index()
    return res


def draw_bar(df, x, y, title=None, orientation='v', width=None, height=None, hover_data=None):
    if orientation == 'h':
        fig = px.bar(df, x=x, y=y, orientation='h', title=title, hover_data=hover_data)
    else:
        fig = px.bar(df, x=x, y=y, title=title, hover_data=hover_data)
    if width or height:
        fig.update_layout(width=width, height=height)
    st.plotly_chart(fig, use_container_width=True)


def draw_pie(df, names, values, title=None, hover_data=None, width=None, height=None):
    fig = px.pie(df, values=values, names=names, hover_data=hover_data, title=title)
    if width or height:
        fig.update_layout(width=width, height=height)
    st.plotly_chart(fig, use_container_width=True)


# -----------------------------
# Tabs implementation
# -----------------------------

def tab_home():
    st.title("AIRBNB DATA ANALYSIS")
    st.write("")
    # show image if present
    if os.path.exists('Airbnb image.png'):
        image1 = Image.open('Airbnb image.png')
        st.image(image1)
    st.header("About Airbnb")
    st.write('''Airbnb is an online marketplace that connects people who want to rent out
              their property with people who are looking for accommodations,
              typically for short stays. Hosts can earn income and guests often find
              Airbnbs to be homier than hotels.''')
    st.header("Background of Airbnb")
    st.write('''Airbnb started in 2007 and has since expanded globally. This project
              analyzes listing-level attributes, availability and geospatial distributions.''')


def tab_price(df):
    st.title("Price Analysis")
    col1, col2 = st.columns(2)

    with col1:
        country = st.selectbox("Select Country", df['country'].dropna().unique())
        df1 = filter_df(df, country=country)
        property_type = st.selectbox("Property type", df1['property_type'].dropna().unique())
        room_type = st.selectbox("Room type", df1['room_type'].dropna().unique())
        df2 = filter_df(df1, property_type=property_type, room_type=room_type)

        # Group price by property_type (sum or mean depends on intent)
        df_bar = safe_groupby_sum(df2, 'property_type', ['price','number_of_reviews'])
        draw_bar(df_bar, x='property_type', y='price', title='Total Price by Property Type', width=600, height=500, hover_data=['number_of_reviews'])

    with col2:
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        proper_ty = st.selectbox("Select property (for response-time pie)", df2['property_type'].dropna().unique())
        df4 = df2[df2['property_type'] == proper_ty]
        if not df4.empty and 'host_response_time' in df4.columns:
            df_pie = df4.groupby('host_response_time')['price'].sum().reset_index()
            draw_pie(df_pie, names='host_response_time', values='price', title='Price by Host Response Time', width=600, height=500)
        else:
            st.info("No host_response_time column or no data for this selection")

    # Additional grouped bars
    if 'host_response_time' in df2.columns:
        hostresp = st.selectbox("Select host response time for bed-type breakdown", df2['host_response_time'].dropna().unique())
        df5 = df2[df2['host_response_time'] == hostresp]
        if not df5.empty:
            df_do_bar = safe_groupby_sum(df5, 'bed_type', ['minimum_nights','maximum_nights','price'])
            draw_bar(df_do_bar, x='bed_type', y=['minimum_nights','maximum_nights'], title='Min/Max nights by Bed Type', width=600, height=500)

            df_do_bar_2 = safe_groupby_sum(df5, 'bed_type', ['bedrooms','beds','accommodates'])
            draw_bar(df_do_bar_2, x='bed_type', y=['bedrooms','beds','accommodates'], title='Bedrooms / Beds / Accommodates by Bed Type', width=600, height=500)


def tab_availability(df):
    st.title("Availability Analysis")
    col1, col2 = st.columns(2)
    with col1:
        country = st.selectbox("Country (availability)", df['country'].dropna().unique(), key='avail_country')
        df1 = df[df['country'] == country]
        property_ty = st.selectbox("Property (availability)", df1['property_type'].dropna().unique(), key='avail_property')
        df2 = df1[df1['property_type'] == property_ty]
        # Sunburst plots for availability
        if not df2.empty:
            for days, title in [("availability_30","Availability 30"), ("availability_60","Availability 60"), ("availability_90","Availability 90"), ("availability_365","Availability 365")]:
                if days in df2.columns:
                    fig = px.sunburst(df2, path=['room_type','bed_type','is_location_exact'], values=days, title=title)
                    st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data for chosen country/property")

    # Availability by host_response_time
    if 'host_response_time' in df.columns:
        rt = st.selectbox('Room type (availability aggregation)', df2['room_type'].dropna().unique() if not df2.empty else [], key='avail_rt')
        if rt:
            df3 = df2[df2['room_type'] == rt]
            cols = [c for c in ['availability_30','availability_60','availability_90','availability_365','price'] if c in df3.columns]
            if cols:
                df_grp = df3.groupby('host_response_time')[cols].sum(min_count=1).reset_index()
                draw_bar(df_grp, x='host_response_time', y=[c for c in cols if c != 'price'], title='Availability by host response time', width=1000)



def tab_location(df):
    st.title("Location Analysis")
    country = st.selectbox("Country (location)", df['country'].dropna().unique(), key='loc_country')
    df1 = df[df['country'] == country]
    prop = st.selectbox("Property type (location)", df1['property_type'].dropna().unique(), key='loc_prop')
    df2 = df1[df1['property_type'] == prop]

    # Price segmentation: use quantiles instead of brittle manual percent of range
    if 'price' not in df2.columns or df2['price'].dropna().empty:
        st.warning('No price column or no price data after filtering')
        return

    low = float(df2['price'].quantile(0.33))
    mid = float(df2['price'].quantile(0.66))
    choice = st.radio('Select price segment', [f'Lower (<= {low:.2f})', f'Mid ({low:.2f} - {mid:.2f})', f'High (> {mid:.2f})'], key='price_segment')

    if 'Lower' in choice:
        df_sel = df2[df2['price'] <= low]
    elif 'Mid' in choice:
        df_sel = df2[(df2['price'] > low) & (df2['price'] <= mid)]
    else:
        df_sel = df2[df2['price'] > mid]

    st.dataframe(df_sel)

    # correlation table for numeric columns (drop obviously textual cols)
    exclude = ['listing_url','name','images','host_url','host_name','host_location','street','suburb','market','country']
    numeric_df = df_sel.select_dtypes(include=['number'])
    if not numeric_df.empty:
        st.subheader('Correlation (numeric columns)')
        st.dataframe(numeric_df.corr())

    # grouping examples
    if 'accommodates' in df_sel.columns:
        grp = safe_groupby_sum(df_sel, 'accommodates', ['cleaning_fee','bedrooms','beds'])
        draw_bar(grp, x='accommodates', y=['cleaning_fee','bedrooms','beds'], title='Accommodates grouping', width=1000)

    if 'room_type' in df_sel.columns:
        rt = st.selectbox('Room type (location-level charts)', df_sel['room_type'].dropna().unique(), key='loc_rt')
        df_rt = df_sel[df_sel['room_type'] == rt]
        if not df_rt.empty and 'market' in df_rt.columns:
            # horizontal bar by market using counts
            market_ct = df_rt['market'].value_counts().reset_index()
            market_ct.columns = ['market', 'count']
            draw_bar(market_ct, x='count', y='market', title='Listings by Market', orientation='h', width=1000)



def tab_geo(df):
    st.title('Geospatial Visualization')
    if 'latitude' not in df.columns or 'longitude' not in df.columns:
        st.warning('No latitude/longitude columns available')
        return
    # allow user to filter by country to zoom in
    country = st.selectbox('Filter map by country (optional)', ['All'] + list(df['country'].dropna().unique()), key='map_country')
    df_map = df.copy()
    if country != 'All':
        df_map = df_map[df_map['country'] == country]
    if df_map.empty:
        st.info('No points to show for this selection')
        return

    fig = px.scatter_mapbox(df_map, lat='latitude', lon='longitude', color='price' if 'price' in df_map.columns else None,
                             size='accommodates' if 'accommodates' in df_map.columns else None, hover_name='name' if 'name' in df_map.columns else None,
                             mapbox_style='carto-positron', zoom=3)
    fig.update_layout(height=700, margin={'r':0,'t':40,'l':0,'b':0})
    st.plotly_chart(fig, use_container_width=True)



def tab_top(df):
    st.title('Top Charts')
    country = st.selectbox('Country (top)', df['country'].dropna().unique(), key='top_country')
    df1 = df[df['country'] == country]
    prop = st.selectbox('Property (top)', df1['property_type'].dropna().unique(), key='top_prop')
    df2 = df1[df1['property_type'] == prop]

    df_price = df2.groupby('host_neighbourhood')['price'].agg(['sum','mean']).reset_index().rename(columns={'sum':'Total_price','mean':'Average_price'})

    col1, col2 = st.columns(2)
    with col1:
        draw_bar(df_price.sort_values('Total_price', ascending=False), x='Total_price', y='host_neighbourhood', orientation='h', title='Total Price by Neighbourhood', width=600, height=800)
    with col2:
        draw_bar(df_price.sort_values('Average_price', ascending=False), x='Average_price', y='host_neighbourhood', orientation='h', title='Average Price by Neighbourhood', width=600, height=800)

    # Top listings by price
    room_type = st.selectbox('Room Type (top listings)', df2['room_type'].dropna().unique(), key='top_room')
    df3 = df2[df2['room_type'] == room_type].sort_values('price', ascending=False).head(100)
    if not df3.empty:
        draw_bar(df3, x='name', y='price', title='Top listings by price', width=1200, height=600)


# -----------------------------
# App layout
# -----------------------------

with st.sidebar:
    menu = option_menu("Main Menu", ["Home", "Data Exploration", "About"], icons=['house','bar-chart','info'], menu_icon='cast')

if menu == 'Home':
    tab_home()

elif menu == 'Data Exploration':
    st.header('Data source & upload')
    # uploader: user can upload a CSV (preferred) or app will use DEFAULT_PATH
    uploaded = st.file_uploader('Upload Airbnb CSV (optional)', type=['csv'])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        # fallback to detected _df
        if _df is None:
            st.info('No default Airbnb.csv found next to script. Please upload the CSV.')
            st.stop()
        df = _df

    # basic cleaning
    df = try_cast_numeric_cols(df)

    tabs = st.tabs(["Price", "Availability", "Location", "Geospatial", "Top Charts"])
    with tabs[0]:
        tab_price(df)
    with tabs[1]:
        tab_availability(df)
    with tabs[2]:
        tab_location(df)
    with tabs[3]:
        tab_geo(df)
    with tabs[4]:
        tab_top(df)

else:
    st.header('About This Project')
    st.write("This Streamlit app is a cleaned and modular rewrite for Airbnb data EDA and visualization.")
    st.write('Key steps: data collection, cleaning, EDA, visualization, geospatial analysis.')

# Footer note
st.markdown('---')
st.caption('Built for clean EDA. Put Airbnb.csv next to this script or upload via the UI.')
