
## ============================================================
## KENYA CLIMATE CHANGE, AIR POLLUTION AND ENVIRONMENTAL HEALTH
## INTELLIGENCE DASHBOARD
## Developed with Streamlit and Plotly
## Interface inspired by shinydashboard in R
## DataQuest Solutions
## ============================================================

import os
import json
import re
import warnings
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

warnings.filterwarnings("ignore")

## ============================================================
## 1. PAGE CONFIGURATION
## ============================================================

st.set_page_config(
    page_title="Kenya Environmental Health Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

## ============================================================
## 2. PROJECT PATHS
## ============================================================

BASE_DIR = Path(__file__).resolve().parent

MAIN_DATA_FILE = BASE_DIR / "kenya_environment_health_monthly.csv"
AIR_DATA_FILE = BASE_DIR / "air_quality_data.csv"
CLIMATE_DATA_FILE = BASE_DIR / "climate_data.csv"
POPULATION_DATA_FILE = BASE_DIR / "population_exposure_data.csv"
HEALTH_DATA_FILE = BASE_DIR / "health_outcomes_data.csv"
COUNTY_DATA_FILE = BASE_DIR / "county_reference.csv"
DICTIONARY_FILE = BASE_DIR / "data_dictionary.csv"
GEOJSON_FILE = BASE_DIR / "kenya_counties.geojson"





## ============================================================
## 3. DATAQUEST BRANDING AND THEME
## ============================================================

NAVY = "#0d2853"
ORANGE = "#ff7a38"
BLUE = "#3c8dbc"
DARK = "#222d32"
DARKER = "#1a2226"
LIGHT_BG = "#ecf0f5"
WHITE = "#ffffff"
TEXT = "#333333"
MUTED = "#777777"
GREEN = "#00a65a"
RED = "#dd4b39"
YELLOW = "#f39c12"
PURPLE = "#605ca8"


## ============================================================
## 4. CUSTOM CSS
## ============================================================

st.markdown(
    f"""
    <style>

    /* ========================================================
       GLOBAL APPLICATION
    ======================================================== */

    html, body {{
        width: 100%;
        min-width: 0;
        margin: 0 !important;
        padding: 0 !important;
    }}

    [data-testid="stApp"] {{
        width: 100%;
        min-width: 0;
        background-color: {LIGHT_BG};
        color: {TEXT};
        font-family: 'Segoe UI', Arial, sans-serif;
    }}

    [data-testid="stAppViewContainer"] {{
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
        background-color: {LIGHT_BG};
    }}

    [data-testid="stHeader"] {{
        background: transparent;
        height: 3rem;
        z-index: 999999 !important;
    }}

    /* ========================================================
       MAIN BODY - FULL AVAILABLE WIDTH
    ======================================================== */

    [data-testid="stMain"] {{
        flex: 1 1 auto !important;
        width: auto !important;
        min-width: 0 !important;
        max-width: none !important;
        margin: 0 !important;
        padding: 0 !important;
        box-sizing: border-box !important;
    }}

    [data-testid="stMainBlockContainer"],
    .block-container {{
        width: 100% !important;
        max-width: none !important;
        min-width: 0 !important;
        margin: 0 !important;
        padding-top: 3.8rem !important;
        padding-left: 0.8rem !important;
        padding-right: 0.8rem !important;
        padding-bottom: 2rem !important;
        box-sizing: border-box !important;
    }}

    [data-testid="stVerticalBlock"] {{
        min-width: 0;
        max-width: 100%;
        box-sizing: border-box;
    }}

    [data-testid="stHorizontalBlock"] {{
        width: 100%;
        min-width: 0;
        max-width: 100%;
        box-sizing: border-box;
    }}

    [data-testid="column"] {{
        min-width: 0;
        box-sizing: border-box;
    }}

    /* ========================================================
       TOP NAVIGATION HEADER
    ======================================================== */

    .top-header {{
        background: linear-gradient(90deg, {NAVY}, #17477f);
        color: {WHITE};
        padding: 17px 24px;
        margin: 0 0 22px 0;
        border-bottom: 4px solid {ORANGE};
        border-radius: 3px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.15);
        width: 100%;
        box-sizing: border-box;
    }}

    .top-header h1 {{
        color: {WHITE};
        font-size: 23px;
        font-weight: 700;
        margin: 0;
        padding: 0;
    }}

    .top-header p {{
        color: #dce6f2;
        margin: 5px 0 0 0;
        font-size: 12px;
    }}

    /* ========================================================
       SIDEBAR - SHINYDASHBOARD STYLE
    ======================================================== */

    [data-testid="stSidebar"] {{
        background-color: {DARK};
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background-color: {DARK};
    }}

    [data-testid="stSidebar"] * {{
        color: #d5dce0;
    }}

    [data-testid="stSidebar"] label {{
        color: #d5dce0 !important;
        font-size: 13px;
    }}

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
        color: #d5dce0;
    }}

    .sidebar-brand {{
        background-color: {DARKER};
        margin: -15px -15px 18px -15px;
        padding: 20px 15px;
        border-bottom: 3px solid {ORANGE};
        text-align: center;
    }}

    .sidebar-brand h2 {{
        color: {WHITE};
        font-size: 19px;
        font-weight: 700;
        margin: 0;
    }}

    .sidebar-brand p {{
        color: #aab7c4;
        font-size: 11px;
        margin: 5px 0 0 0;
    }}

    .sidebar-section {{
        color: #8b9ba5;
        font-size: 10px;
        font-weight: bold;
        letter-spacing: 1px;
        margin-top: 18px;
        margin-bottom: 8px;
    }}

    /* Sidebar radio navigation */

    [data-testid="stSidebar"] [role="radiogroup"] {{
        gap: 4px;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label {{
        background-color: transparent;
        border-radius: 3px;
        padding: 8px 10px;
        margin: 0;
        border-left: 3px solid transparent;
        transition: all 0.2s ease;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {{
        background-color: #35434b;
        border-left: 3px solid {ORANGE};
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{
        background-color: #1e282c;
        border-left: 3px solid {BLUE};
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label p {{
        font-size: 12px;
    }}

    /* ========================================================
       PAGE TITLES
    ======================================================== */

    .page-title {{
        color: {NAVY};
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 2px;
    }}

    .page-subtitle {{
        color: {MUTED};
        font-size: 12px;
        margin-bottom: 20px;
    }}

    .section-heading {{
        color: {NAVY};
        font-size: 16px;
        font-weight: 700;
        padding-bottom: 8px;
        margin-top: 14px;
        margin-bottom: 12px;
        border-bottom: 2px solid #d2d6de;
    }}

    /* ========================================================
       KPI BOXES
    ======================================================== */

    .kpi-box {{
        background: {WHITE};
        border-radius: 3px;
        min-height: 112px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.12);
        position: relative;
        overflow: hidden;
        margin-bottom: 12px;
        display: flex;
        width: 100%;
        box-sizing: border-box;
    }}

    .kpi-icon {{
        width: 78px;
        min-width: 78px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: {WHITE};
        font-size: 29px;
    }}

    .kpi-content {{
        padding: 13px 12px;
        flex: 1;
        min-width: 0;
    }}

    .kpi-value {{
        font-size: 23px;
        font-weight: 700;
        color: #333;
        line-height: 1.3;
    }}

    .kpi-label {{
        font-size: 11px;
        color: #777;
        margin-top: 4px;
    }}

    .kpi-footer {{
        font-size: 10px;
        color: #999;
        margin-top: 5px;
    }}

    /* ========================================================
       DASHBOARD INFORMATION BOXES
    ======================================================== */

    .dashboard-box {{
        background: {WHITE};
        border-top: 3px solid {BLUE};
        border-radius: 3px;
        padding: 15px;
        margin-bottom: 16px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.10);
        width: 100%;
        box-sizing: border-box;
    }}

    .dashboard-box h4 {{
        color: {NAVY};
        font-size: 14px;
        font-weight: 700;
        margin: 0 0 10px 0;
    }}

    .dashboard-box p {{
        color: #666;
        font-size: 12px;
        line-height: 1.6;
    }}

    .info-strip {{
        background: {WHITE};
        border-left: 4px solid {ORANGE};
        padding: 12px 15px;
        margin-bottom: 15px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.08);
        font-size: 12px;
        box-sizing: border-box;
    }}

    /* ========================================================
       CHART CONTAINERS
    ======================================================== */

    [data-testid="stPlotlyChart"] {{
        background: {WHITE};
        border-radius: 3px;
        padding: 5px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.08);
        margin-bottom: 14px;
        width: 100%;
        box-sizing: border-box;
    }}

    /* ========================================================
       FILTERS AND INPUTS
    ======================================================== */

    [data-testid="stSelectbox"] label,
    [data-testid="stMultiSelect"] label,
    [data-testid="stDateInput"] label {{
        color: {NAVY} !important;
        font-size: 12px;
        font-weight: 600;
    }}

    div[data-baseweb="select"] > div {{
        border-radius: 3px;
    }}

    /* ========================================================
       BUTTONS
    ======================================================== */

    .stDownloadButton button,
    .stButton button {{
        background-color: {NAVY};
        color: {WHITE};
        border-radius: 3px;
        border: none;
        font-size: 12px;
        font-weight: 600;
    }}

    .stDownloadButton button:hover,
    .stButton button:hover {{
        background-color: {ORANGE};
        color: {WHITE};
        border: none;
    }}

    /* ========================================================
       TABLES
    ======================================================== */

    [data-testid="stDataFrame"] {{
        background: {WHITE};
        border-radius: 3px;
        width: 100%;
    }}

    /* ========================================================
       FOOTER
    ======================================================== */

    .dashboard-footer {{
        margin-top: 35px;
        padding: 16px;
        background: {NAVY};
        color: {WHITE};
        text-align: center;
        border-top: 3px solid {ORANGE};
        font-size: 11px;
        width: 100%;
        box-sizing: border-box;
    }}

    .dashboard-footer strong {{
        color: {WHITE};
    }}

    /* ========================================================
       STREAMLIT CONTROLS
    ======================================================== */

    [data-testid="stToolbar"] {{
        visibility: visible !important;
        display: flex !important;
        z-index: 999999 !important;
    }}

    footer {{
        visibility: hidden;
    }}

    /* ========================================================
       RESPONSIVE DESIGN
    ======================================================== */

    @media (max-width: 768px) {{

        [data-testid="stMainBlockContainer"],
        .block-container {{
            padding-top: 3.5rem !important;
            padding-left: 0.55rem !important;
            padding-right: 0.55rem !important;
        }}

        .top-header {{
            padding: 14px 15px;
        }}

        .top-header h1 {{
            font-size: 19px;
        }}

        .kpi-value {{
            font-size: 20px;
        }}

        .kpi-icon {{
            width: 60px;
            min-width: 60px;
            font-size: 23px;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True
)


## ============================================================
## 5. DATA LOADING FUNCTIONS
## ============================================================

@st.cache_data
def load_csv(path):
    if not path.exists():
        return pd.DataFrame()

    try:
        df = pd.read_csv(path)
        return df
    except Exception:
        return pd.DataFrame()


@st.cache_data
def load_geojson(path):
    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return None


## Load all datasets

main_df = load_csv(MAIN_DATA_FILE)
air_df = load_csv(AIR_DATA_FILE)
climate_df = load_csv(CLIMATE_DATA_FILE)
population_df = load_csv(POPULATION_DATA_FILE)
health_df = load_csv(HEALTH_DATA_FILE)
county_df = load_csv(COUNTY_DATA_FILE)
dictionary_df = load_csv(DICTIONARY_FILE)

kenya_geojson = load_geojson(GEOJSON_FILE)

## ============================================================
## 6. VALIDATE MAIN DATA
## ============================================================

if main_df.empty:
    st.error(
        "The main dataset could not be loaded. "
        "Please ensure kenya_environment_health_monthly.csv "
        "is in the same folder as app.py."
    )
    st.stop()

required_columns = [
    "month",
    "county"
]

missing_columns = [
    col for col in required_columns
    if col not in main_df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

main_df["month"] = pd.to_datetime(
    main_df["month"],
    errors="coerce"
)

main_df = main_df.dropna(subset=["month", "county"])

main_df["year"] = main_df["month"].dt.year
main_df["month_number"] = main_df["month"].dt.month

main_df["county"] = (
    main_df["county"]
    .astype(str)
    .str.strip()
)

## Convert numeric columns

for column in main_df.columns:
    if column not in ["county", "month", "pm25_category"]:
        main_df[column] = pd.to_numeric(
            main_df[column],
            errors="coerce"
        )

## ============================================================
## 7. COMMON UTILITIES
## ============================================================

def format_number(value, decimals=1):
    if pd.isna(value):
        return "N/A"

    return f"{value:,.{decimals}f}"


def safe_mean(data, column):
    if column not in data.columns:
        return np.nan

    return data[column].mean()


def safe_sum(data, column):
    if column not in data.columns:
        return np.nan

    return data[column].sum()


def normalize_county(name):
    name = str(name).strip().lower()
    name = re.sub(r"[^a-z0-9]", "", name)

    if name.endswith("county"):
        name = name[:-6]

    return name


def create_kpi(label, value, icon, color, footer=""):
    st.markdown(
        f"""
        <div class="kpi-box">
            <div class="kpi-icon" style="background:{color}">
                {icon}
            </div>
            <div class="kpi-content">
                <div class="kpi-value">{value}</div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-footer">{footer}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="page-title">{title}</div>
        <div class="page-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def section_heading(title):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )


def create_chart(fig, height=390):
    fig.update_layout(
        height=height,
        template="plotly_white",
        font=dict(
            family="Segoe UI, Arial",
            size=11,
            color=TEXT
        ),
        title_font=dict(
            size=14,
            color=NAVY
        ),
        margin=dict(
            l=35,
            r=25,
            t=55,
            b=35
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        hoverlabel=dict(
            bgcolor="white",
            font_size=11
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def create_line_chart(
    data,
    x,
    y,
    title,
    color=None,
    labels=None
):
    if x not in data.columns or y not in data.columns:
        st.info(f"Required variables for {title} are unavailable.")
        return

    chart = px.line(
        data,
        x=x,
        y=y,
        color=color,
        markers=True,
        title=title,
        labels=labels
    )

    chart.update_traces(
        line=dict(width=2.5)
    )

    create_chart(chart)


def create_bar_chart(
    data,
    x,
    y,
    title,
    color=None,
    orientation="v"
):
    if data is None or data.empty:
        st.info(f"No data available for {title}.")
        return

    ## Validate required columns
    required_columns = [x, y]

    if color is not None:
        required_columns.append(color)

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        st.warning(
            f"Required variables for {title} are unavailable: "
            f"{', '.join(missing_columns)}."
        )
        return

    ## Copy data to preserve original dataset
    chart_data = data.copy()

    ## The y variable always represents the numeric bar value
    chart_data[y] = pd.to_numeric(
        chart_data[y]
        .astype(str)
        .str.strip()
        .str.replace(",", "", regex=False)
        .str.replace("%", "", regex=False),
        errors="coerce"
    )

    ## Remove infinite and missing numeric observations
    chart_data[y] = chart_data[y].replace(
        [float("inf"), float("-inf")],
        float("nan")
    )

    chart_data = chart_data.dropna(subset=[x, y])

    if chart_data.empty:
        st.warning(
            f"No valid numeric observations are available for {title}."
        )

        with st.expander(f"Data diagnostics: {title}"):
            st.write("Category variable:", x)
            st.write("Numeric variable:", y)
            st.write("Original rows:", len(data))
            st.write("Valid rows:", len(chart_data))
            st.write("Original numeric values:")
            st.write(data[y].head(15))

        return

    ## Generate horizontal or vertical bar chart
    if orientation == "h":
        chart = px.bar(
            chart_data,
            x=y,
            y=x,
            color=color,
            orientation="h",
            title=title,
            text_auto=".2s"
        )

        chart.update_layout(
            xaxis_title=y,
            yaxis_title=x,
            yaxis={"categoryorder": "total ascending"}
        )

    else:
        chart = px.bar(
            chart_data,
            x=x,
            y=y,
            color=color,
            orientation="v",
            title=title,
            text_auto=".2s"
        )

        chart.update_layout(
            xaxis_title=x,
            yaxis_title=y
        )

    ## Apply consistent dashboard layout
    chart.update_layout(
        height=450,
        margin=dict(l=20, r=20, t=65, b=40),
        showlegend=True if color is not None else False
    )

    ## Render chart using existing dashboard styling
    create_chart(chart)


def create_county_map(
    data,
    variable,
    title,
    geojson,
    color_scale="OrRd"
):
    ## Check GeoJSON availability

    if geojson is None:
        st.warning(
            "County GeoJSON not found. "
            "Place kenya_counties.geojson in the project folder."
        )
        return

    if variable not in data.columns:
        st.info(f"{variable} is unavailable in the selected data.")
        return

    if "county" not in data.columns:
        st.info("County variable is unavailable.")
        return

    features = geojson.get("features", [])

    if not features:
        st.warning("The GeoJSON file contains no geographic features.")
        return

    ## Identify the county name property in the GeoJSON

    possible_properties = [
        "shapeName",
        "county",
        "County",
        "COUNTY",
        "name",
        "NAME_1",
        "NAME",
        "admin",
        "ADM1_EN",
        "county_name"
    ]

    selected_property = None

    for feature in features:
        properties = feature.get("properties", {})

        for property_name in possible_properties:
            if property_name in properties:
                selected_property = property_name
                break

        if selected_property:
            break

    if selected_property is None:
        st.error(
            "Could not identify the county-name field in the GeoJSON. "
            "Inspect its properties and update possible_properties "
            "in create_county_map()."
        )
        return

    ## Aggregate data by county

    map_data = (
        data.groupby("county", as_index=False)[variable]
        .mean()
    )

    ## Normalize county names

    map_data["county_key"] = map_data["county"].apply(
        normalize_county
    )

    ## Add normalized county names to GeoJSON features

    for feature in features:
        properties = feature.get("properties", {})

        geo_name = properties.get(selected_property)

        properties["_county_key"] = normalize_county(geo_name)

    ## Identify matching counties

    feature_values = {
        feature["properties"].get("_county_key")
        for feature in features
    }

    map_data = map_data[
        map_data["county_key"].isin(feature_values)
    ].copy()

    if map_data.empty:
        st.warning(
            "No county names matched between the dataset and GeoJSON. "
            "Check county naming conventions."
        )
        return

    ## Update GeoJSON

    geojson["features"] = features

    ## Create county choropleth map using the updated Plotly API

    fig = px.choropleth_map(
        map_data,
        geojson=geojson,
        locations="county_key",
        featureidkey="properties._county_key",
        color=variable,
        color_continuous_scale=color_scale,
        map_style="open-street-map",
        center={
            "lat": 0.5,
            "lon": 37.9
        },
        zoom=5.2,
        opacity=0.75,
        hover_name="county",
        hover_data={
            variable: ":.2f",
            "county_key": False
        },
        title=title
    )

    ## Improve map appearance

    fig.update_layout(
        title=dict(
            text=title,
            font=dict(
                size=18,
                color="#0d2853",
                family="Arial"
            ),
            x=0.02,
            xanchor="left"
        ),
        height=600,
        margin=dict(
            l=0,
            r=0,
            t=65,
            b=0
        ),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        coloraxis_colorbar=dict(
            title=dict(
                text=variable,
                font=dict(
                    color="#0d2853",
                    size=12
                )
            ),
            tickfont=dict(
                color="#333333",
                size=10
            )
        )
    )

    ## Display map

    st.plotly_chart(
        fig,
        width="stretch"
    )
    
def get_top_counties(data, variable, n=10, ascending=False):
    if variable not in data.columns:
        return pd.DataFrame()

    result = (
        data.groupby("county", as_index=False)[variable]
        .mean()
        .sort_values(
            variable,
            ascending=ascending
        )
        .head(n)
    )

    return result


## ============================================================
## 8. GLOBAL FILTERING
## ============================================================

all_counties = sorted(
    main_df["county"].dropna().unique().tolist()
)

all_years = sorted(
    main_df["year"].dropna().unique().astype(int).tolist()
)

if not all_counties or not all_years:
    st.error("No valid county or year information is available.")
    st.stop()

## ============================================================
## 9. SIDEBAR NAVIGATION
## ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
            <h2>🌍 DATAQUEST</h2>
            <p>ENVIRONMENTAL HEALTH INTELLIGENCE</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section">MAIN NAVIGATION</div>',
        unsafe_allow_html=True
    )

    selected_page = st.radio(
        "Navigation",
        [
            "01 | Executive Overview",
            "02 | Air Quality Surveillance",
            "03 | Climate & Meteorology",
            "04 | Geographic Exposure",
            "05 | Environmental Health Outcomes",
            "06 | Exposure–Response Analysis",
            "07 | Methodology & Data Sources"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-section">GLOBAL FILTERS</div>',
        unsafe_allow_html=True
    )

    selected_counties = st.multiselect(
        "Select counties",
        options=all_counties,
        default=all_counties
    )

    selected_years = st.multiselect(
        "Select years",
        options=all_years,
        default=all_years
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-section">APPLICATION INFORMATION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="font-size:11px;">
        <b>Geographic coverage:</b> Kenya<br>
        <b>Administrative level:</b> Counties<br>
        <b>Platform:</b> Streamlit + Plotly<br>
        <b>Developer:</b> DataQuest Solutions
        </p>
        """,
        unsafe_allow_html=True
    )

## Apply filters

if not selected_counties:
    selected_counties = all_counties

if not selected_years:
    selected_years = all_years

filtered_df = main_df[
    main_df["county"].isin(selected_counties)
    & main_df["year"].isin(selected_years)
].copy()

if filtered_df.empty:
    st.warning("No observations match the selected filters.")
    st.stop()

## ============================================================
## 10. TOP HEADER
## ============================================================

st.markdown(
    """
    <div class="top-header">
        <h1>KENYA CLIMATE CHANGE, AIR POLLUTION
        AND ENVIRONMENTAL HEALTH INTELLIGENCE</h1>
        <p>
        Environmental surveillance | Climate analytics |
        Geographic exposure | Environmental epidemiology
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

## ============================================================
## 11. EXECUTIVE OVERVIEW
## ============================================================

if selected_page == "01 | Executive Overview":

    page_header(
        "Executive Overview",
        "National environmental conditions, population exposure "
        "and environmental health indicators."
    )

    total_counties = filtered_df["county"].nunique()

    average_pm25 = safe_mean(
        filtered_df,
        "pm25_ug_m3"
    )

    average_pm10 = safe_mean(
        filtered_df,
        "pm10_ug_m3"
    )

    average_temperature = safe_mean(
        filtered_df,
        "mean_temperature_c"
    )

    total_exposed = safe_sum(
        filtered_df,
        "population_exposed_elevated_pm25_est"
    )

    total_respiratory = safe_sum(
        filtered_df,
        "respiratory_consultations_est"
    )

    total_asthma = safe_sum(
        filtered_df,
        "asthma_consultations_est"
    )

    total_cardiovascular = safe_sum(
        filtered_df,
        "cardiovascular_admissions_est"
    )

    ## KPI ROW 1

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        create_kpi(
            "COUNTIES REPRESENTED",
            format_number(total_counties, 0),
            "📍",
            BLUE,
            "Geographic coverage"
        )

    with k2:
        create_kpi(
            "AVERAGE PM2.5",
            format_number(average_pm25),
            "🌫️",
            RED,
            "µg/m³"
        )

    with k3:
        create_kpi(
            "AVERAGE PM10",
            format_number(average_pm10),
            "💨",
            ORANGE,
            "µg/m³"
        )

    with k4:
        create_kpi(
            "MEAN TEMPERATURE",
            format_number(average_temperature),
            "🌡️",
            YELLOW,
            "Degrees Celsius"
        )

    ## KPI ROW 2

    k5, k6, k7, k8 = st.columns(4)

    with k5:
        create_kpi(
            "ESTIMATED EXPOSED POPULATION",
            format_number(total_exposed, 0),
            "👥",
            PURPLE,
            "Selected observations"
        )

    with k6:
        create_kpi(
            "RESPIRATORY CONSULTATIONS",
            format_number(total_respiratory, 0),
            "🫁",
            RED,
            "Recorded in selected dataset"
        )

    with k7:
        create_kpi(
            "ASTHMA CONSULTATIONS",
            format_number(total_asthma, 0),
            "🏥",
            BLUE,
            "Selected observations"
        )

    with k8:
        create_kpi(
            "CARDIOVASCULAR ADMISSIONS",
            format_number(total_cardiovascular, 0),
            "❤️",
            GREEN,
            "Selected observations"
        )

    ## TEMPORAL OVERVIEW

    section_heading("Environmental and Climate Trends")

    left, right = st.columns(2)

    with left:
        if "pm25_ug_m3" in filtered_df.columns:
            trend = (
                filtered_df.groupby("month", as_index=False)
                ["pm25_ug_m3"].mean()
            )

            create_line_chart(
                trend,
                "month",
                "pm25_ug_m3",
                "Monthly PM2.5 Concentration"
            )

    with right:
        if "mean_temperature_c" in filtered_df.columns:
            trend = (
                filtered_df.groupby("month", as_index=False)
                ["mean_temperature_c"].mean()
            )

            create_line_chart(
                trend,
                "month",
                "mean_temperature_c",
                "Monthly Mean Temperature"
            )

    ## COUNTY RANKINGS

    section_heading("County Environmental Indicators")

    left, right = st.columns(2)

    with left:
        top = get_top_counties(
            filtered_df,
            "pm25_ug_m3",
            10
        )

        if not top.empty:
            create_bar_chart(
                top,
                "county",
                "pm25_ug_m3",
                "Top 10 Counties by Average PM2.5",
                orientation="h"
            )

    with right:
        top = get_top_counties(
            filtered_df,
            "population_exposed_elevated_pm25_est",
            10
        )

        if not top.empty:
            create_bar_chart(
                top,
                "county",
                "population_exposed_elevated_pm25_est",
                "Counties by Estimated Population Exposure",
                orientation="h"
            )

    ## NATIONAL MAP

    section_heading("Geographic Distribution")

    create_county_map(
        filtered_df,
        "pm25_ug_m3",
        "Average PM2.5 Concentration Across Kenyan Counties",
        kenya_geojson
    )


## ============================================================
## 12. AIR QUALITY SURVEILLANCE
## ============================================================

elif selected_page == "02 | Air Quality Surveillance":

    page_header(
        "Air Quality Surveillance",
        "Monitoring particulate matter and selected atmospheric "
        "pollutants across Kenyan counties."
    )

    air_variables = [
        "pm25_ug_m3",
        "pm10_ug_m3",
        "no2_ug_m3",
        "aqi_estimate"
    ]

    available_air = [
        col for col in air_variables
        if col in filtered_df.columns
    ]

    if not available_air:
        st.warning("Air quality variables are unavailable.")
        st.stop()

    selected_pollutant = st.selectbox(
        "Select pollutant for detailed analysis",
        available_air,
        format_func=lambda x: {
            "pm25_ug_m3": "PM2.5 (µg/m³)",
            "pm10_ug_m3": "PM10 (µg/m³)",
            "no2_ug_m3": "NO₂ (µg/m³)",
            "aqi_estimate": "AQI estimate"
        }.get(x, x)
    )

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        create_kpi(
            "MEAN CONCENTRATION",
            format_number(
                filtered_df[selected_pollutant].mean()
            ),
            "🌫️",
            RED
        )

    with k2:
        create_kpi(
            "MAXIMUM CONCENTRATION",
            format_number(
                filtered_df[selected_pollutant].max()
            ),
            "📈",
            ORANGE
        )

    with k3:
        create_kpi(
            "MINIMUM CONCENTRATION",
            format_number(
                filtered_df[selected_pollutant].min()
            ),
            "📉",
            BLUE
        )

    with k4:
        create_kpi(
            "COUNTIES ANALYSED",
            format_number(
                filtered_df["county"].nunique(),
                0
            ),
            "📍",
            GREEN
        )

    ## TEMPORAL TRENDS

    section_heading("Pollutant Concentration Trends")

    trend = (
        filtered_df.groupby("month", as_index=False)
        [available_air].mean()
    )

    fig = px.line(
        trend,
        x="month",
        y=available_air,
        markers=True,
        title="Monthly Air Quality Indicators"
    )

    create_chart(fig, 420)

    ## POLLUTANT COMPARISON

    section_heading("Pollutant Distribution")

    left, right = st.columns(2)

    with left:
        fig = px.box(
            filtered_df,
            x="county",
            y=selected_pollutant,
            title="Pollutant Distribution by County"
        )

        fig.update_layout(
            xaxis_tickangle=-60
        )

        create_chart(fig)

    with right:
        county_pollution = (
            filtered_df.groupby("county", as_index=False)
            [selected_pollutant].mean()
            .sort_values(
                selected_pollutant,
                ascending=False
            )
            .head(15)
        )

        create_bar_chart(
            county_pollution,
            "county",
            selected_pollutant,
            "15 Counties with Highest Mean Concentration",
            orientation="h"
        )

    ## MAP

    section_heading("Spatial Air Quality Distribution")

    create_county_map(
        filtered_df,
        selected_pollutant,
        f"County Distribution of {selected_pollutant}",
        kenya_geojson
    )

    ## WHO COMPARISON

    section_heading("Air Quality Guideline Comparison")

    if "pm25_ug_m3" in filtered_df.columns:

        who_pm25 = 5

        guideline_data = (
            filtered_df.groupby("county", as_index=False)
            ["pm25_ug_m3"].mean()
        )

        guideline_data["WHO guideline"] = who_pm25

        fig = px.bar(
            guideline_data,
            x="county",
            y="pm25_ug_m3",
            title="Mean PM2.5 by County and WHO Annual Guideline Reference"
        )

        fig.add_hline(
            y=who_pm25,
            line_dash="dash",
            line_color=RED,
            annotation_text="WHO annual guideline: 5 µg/m³"
        )

        fig.update_layout(
            xaxis_tickangle=-60
        )

        create_chart(fig)


## ============================================================
## 13. CLIMATE AND METEOROLOGICAL TRENDS
## ============================================================

elif selected_page == "03 | Climate & Meteorology":

    page_header(
        "Climate and Meteorological Trends",
        "Analysis of temperature, rainfall, humidity and wind patterns."
    )

    climate_variables = [
        "mean_temperature_c",
        "rainfall_mm",
        "relative_humidity_pct",
        "wind_speed_kmh"
    ]

    available_climate = [
        col for col in climate_variables
        if col in filtered_df.columns
    ]

    if not available_climate:
        st.warning("Climate variables are unavailable.")
        st.stop()

    c1, c2, c3, c4 = st.columns(4)

    climate_kpis = [
        ("MEAN TEMPERATURE", "mean_temperature_c", "🌡️", YELLOW),
        ("TOTAL RAINFALL", "rainfall_mm", "🌧️", BLUE),
        ("RELATIVE HUMIDITY", "relative_humidity_pct", "💧", PURPLE),
        ("WIND SPEED", "wind_speed_kmh", "💨", GREEN)
    ]

    for container, item in zip(
        [c1, c2, c3, c4],
        climate_kpis
    ):
        label, variable, icon, color = item

        with container:
            create_kpi(
                label,
                format_number(
                    safe_mean(filtered_df, variable)
                ),
                icon,
                color
            )

    ## TEMPERATURE

    section_heading("Temperature Trends")

    if "mean_temperature_c" in filtered_df.columns:

        monthly = (
            filtered_df.groupby("month", as_index=False)
            ["mean_temperature_c"].mean()
        )

        create_line_chart(
            monthly,
            "month",
            "mean_temperature_c",
            "Monthly Mean Temperature"
        )

    ## RAINFALL

    section_heading("Rainfall Trends")

    if "rainfall_mm" in filtered_df.columns:

        monthly = (
            filtered_df.groupby("month", as_index=False)
            ["rainfall_mm"].mean()
        )

        fig = px.bar(
            monthly,
            x="month",
            y="rainfall_mm",
            title="Monthly Mean Rainfall"
        )

        create_chart(fig)

    ## HUMIDITY AND WIND

    section_heading("Atmospheric Conditions")

    left, right = st.columns(2)

    with left:
        if "relative_humidity_pct" in filtered_df.columns:
            create_line_chart(
                filtered_df.groupby(
                    "month",
                    as_index=False
                )["relative_humidity_pct"].mean(),
                "month",
                "relative_humidity_pct",
                "Relative Humidity Trends"
            )

    with right:
        if "wind_speed_kmh" in filtered_df.columns:
            create_line_chart(
                filtered_df.groupby(
                    "month",
                    as_index=False
                )["wind_speed_kmh"].mean(),
                "month",
                "wind_speed_kmh",
                "Wind Speed Trends"
            )

    ## TEMPERATURE AND RAINFALL RELATIONSHIP

    section_heading("Temperature and Rainfall Relationship")

    if (
        "mean_temperature_c" in filtered_df.columns
        and "rainfall_mm" in filtered_df.columns
    ):

        fig = px.scatter(
            filtered_df,
            x="rainfall_mm",
            y="mean_temperature_c",
            color="county",
            title="Temperature versus Rainfall",
            opacity=0.6
        )

        create_chart(fig)

    ## GEOGRAPHIC CLIMATE ANALYSIS

    section_heading("Geographic Climate Distribution")

    climate_map_variable = st.selectbox(
        "Choose climate indicator for mapping",
        available_climate
    )

    create_county_map(
        filtered_df,
        climate_map_variable,
        f"County Distribution of {climate_map_variable}",
        kenya_geojson,
        color_scale="Blues"
    )


## ============================================================
## 14. GEOGRAPHIC EXPOSURE AND POPULATION ASSESSMENT
## ============================================================

elif selected_page == "04 | Geographic Exposure":

    page_header(
        "Geographic Exposure and Population Assessment",
        "County-level population distribution and environmental exposure."
    )

    population_variables = [
        "population_estimate",
        "urbanicity_index",
        "population_exposed_elevated_pm25_pct",
        "population_exposed_elevated_pm25_est"
    ]

    available_population = [
        col for col in population_variables
        if col in filtered_df.columns
    ]

    if not available_population:
        st.warning("Population and exposure indicators are unavailable.")
        st.stop()

    p1, p2, p3, p4 = st.columns(4)

    with p1:
        create_kpi(
            "POPULATION REPRESENTED",
            format_number(
                safe_mean(
                    filtered_df.groupby(
                        ["county", "year"]
                    )["population_estimate"].mean().reset_index(),
                    "population_estimate"
                ),
                0
            ),
            "👥",
            BLUE
        )

    with p2:
        create_kpi(
            "MEAN URBANICITY INDEX",
            format_number(
                safe_mean(filtered_df, "urbanicity_index")
            ),
            "🏙️",
            PURPLE
        )

    with p3:
        create_kpi(
            "MEAN EXPOSURE SHARE",
            format_number(
                safe_mean(
                    filtered_df,
                    "population_exposed_elevated_pm25_pct"
                )
            ),
            "🌫️",
            RED,
            "Percentage"
        )

    with p4:
        create_kpi(
            "ESTIMATED EXPOSED POPULATION",
            format_number(
                safe_sum(
                    filtered_df,
                    "population_exposed_elevated_pm25_est"
                ),
                0
            ),
            "📍",
            ORANGE
        )

    ## POPULATION DISTRIBUTION

    section_heading("Population Distribution Across Counties")

    population_by_county = (
        filtered_df.groupby("county", as_index=False)
        ["population_estimate"].mean()
        .sort_values(
            "population_estimate",
            ascending=False
        )
    )

    create_bar_chart(
        population_by_county.head(20),
        "county",
        "population_estimate",
        "Population Distribution by County",
        orientation="h"
    )

    ## EXPOSURE ANALYSIS

    section_heading("Environmental Exposure Assessment")

    left, right = st.columns(2)

    with left:
        exposure = (
            filtered_df.groupby("county", as_index=False)
            ["population_exposed_elevated_pm25_est"].mean()
            .sort_values(
                "population_exposed_elevated_pm25_est",
                ascending=False
            )
            .head(15)
        )

        create_bar_chart(
            exposure,
            "county",
            "population_exposed_elevated_pm25_est",
            "Estimated Population Exposed by County",
            orientation="h"
        )

    with right:
        if "population_exposed_elevated_pm25_pct" in filtered_df.columns:

            fig = px.histogram(
                filtered_df,
                x="population_exposed_elevated_pm25_pct",
                nbins=25,
                title="Distribution of Population Exposure Percentage"
            )

            create_chart(fig)

    ## EXPOSURE MAP

    section_heading("Spatial Population Exposure")

    exposure_variable = st.selectbox(
        "Select exposure indicator",
        [
            col for col in [
                "population_exposed_elevated_pm25_pct",
                "population_exposed_elevated_pm25_est",
                "urbanicity_index",
                "population_estimate"
            ]
            if col in filtered_df.columns
        ]
    )

    create_county_map(
        filtered_df,
        exposure_variable,
        f"Geographic Distribution of {exposure_variable}",
        kenya_geojson,
        color_scale="YlOrRd"
    )

    ## EXPOSURE TABLE

    section_heading("County Exposure Summary")

    summary_columns = [
        "county",
        "population_estimate",
        "urbanicity_index",
        "population_exposed_elevated_pm25_pct",
        "population_exposed_elevated_pm25_est"
    ]

    summary_columns = [
        col for col in summary_columns
        if col in filtered_df.columns
    ]

    exposure_table = (
        filtered_df.groupby("county", as_index=False)
        [summary_columns[1:]]
        .mean()
    )

    st.dataframe(
        exposure_table,
        use_container_width=True,
        hide_index=True
    )


## ============================================================
## 15. ENVIRONMENTAL HEALTH OUTCOMES
## ============================================================

elif selected_page == "05 | Environmental Health Outcomes":

    page_header(
        "Environmental Health Outcomes",
        "Analysis of respiratory, asthma and cardiovascular health indicators."
    )

    health_variables = [
        "respiratory_consultation_rate_per_100k_year",
        "respiratory_consultations_est",
        "asthma_consultation_rate_per_100k_year",
        "asthma_consultations_est",
        "cardiovascular_admission_rate_per_100k_year",
        "cardiovascular_admissions_est"
    ]

    available_health = [
        col for col in health_variables
        if col in filtered_df.columns
    ]

    if not available_health:
        st.warning("Health outcome variables are unavailable.")
        st.stop()

    h1, h2, h3 = st.columns(3)

    with h1:
        create_kpi(
            "RESPIRATORY CONSULTATIONS",
            format_number(
                safe_sum(
                    filtered_df,
                    "respiratory_consultations_est"
                ),
                0
            ),
            "🫁",
            RED
        )

    with h2:
        create_kpi(
            "ASTHMA CONSULTATIONS",
            format_number(
                safe_sum(
                    filtered_df,
                    "asthma_consultations_est"
                ),
                0
            ),
            "🏥",
            BLUE
        )

    with h3:
        create_kpi(
            "CARDIOVASCULAR ADMISSIONS",
            format_number(
                safe_sum(
                    filtered_df,
                    "cardiovascular_admissions_est"
                ),
                0
            ),
            "❤️",
            GREEN
        )

    ## OUTCOME SELECTOR

    section_heading("Health Outcome Trends")

    selected_outcome = st.selectbox(
        "Select health outcome",
        available_health,
        format_func=lambda x: x.replace("_", " ").title()
    )

    monthly_outcome = (
        filtered_df.groupby("month", as_index=False)
        [selected_outcome].mean()
    )

    create_line_chart(
        monthly_outcome,
        "month",
        selected_outcome,
        f"Monthly Trend: {selected_outcome.replace('_', ' ').title()}"
    )

    ## COUNTY COMPARISON

    section_heading("County-Level Health Outcome Comparisons")

    left, right = st.columns(2)

    with left:
        rate_variables = [
            col for col in available_health
            if "rate" in col
        ]

        if rate_variables:
            selected_rate = st.selectbox(
                "Select consultation/admission rate",
                rate_variables
            )

            county_rate = (
                filtered_df.groupby("county", as_index=False)
                [selected_rate].mean()
                .sort_values(
                    selected_rate,
                    ascending=False
                )
                .head(15)
            )

            create_bar_chart(
                county_rate,
                "county",
                selected_rate,
                "Counties with Highest Mean Outcome Rates",
                orientation="h"
            )

    with right:
        count_variables = [
            col for col in available_health
            if "est" in col
        ]

        if count_variables:
            selected_count = st.selectbox(
                "Select estimated outcome count",
                count_variables
            )

            county_count = (
                filtered_df.groupby("county", as_index=False)
                [selected_count].mean()
                .sort_values(
                    selected_count,
                    ascending=False
                )
                .head(15)
            )

            create_bar_chart(
                county_count,
                "county",
                selected_count,
                "Counties with Highest Mean Outcome Counts",
                orientation="h"
            )

    ## HEALTH OUTCOME MAP

    section_heading("Geographic Distribution of Health Outcomes")

    map_outcome = st.selectbox(
        "Select health indicator for mapping",
        available_health
    )

    create_county_map(
        filtered_df,
        map_outcome,
        f"County Distribution of {map_outcome}",
        kenya_geojson,
        color_scale="Reds"
    )

    ## HEALTH OUTCOME TABLE

    section_heading("Health Outcome Summary Table")

    health_summary = (
        filtered_df.groupby("county", as_index=False)
        [available_health].mean()
    )

    st.dataframe(
        health_summary,
        use_container_width=True,
        hide_index=True
    )


## ============================================================
## 16. EXPOSURE–RESPONSE AND HEALTH IMPACT EXPLORATION
## ============================================================

elif selected_page == "06 | Exposure–Response Analysis":

    page_header(
        "Exposure–Response and Health Impact Exploration",
        "Statistical exploration of environmental exposures and health indicators."
    )

    exposure_variables = [
        "pm25_ug_m3",
        "pm10_ug_m3",
        "no2_ug_m3",
        "mean_temperature_c",
        "rainfall_mm",
        "relative_humidity_pct",
        "wind_speed_kmh"
    ]

    outcome_variables = [
        "respiratory_consultation_rate_per_100k_year",
        "asthma_consultation_rate_per_100k_year",
        "cardiovascular_admission_rate_per_100k_year"
    ]

    available_exposures = [
        col for col in exposure_variables
        if col in filtered_df.columns
    ]

    available_outcomes = [
        col for col in outcome_variables
        if col in filtered_df.columns
    ]

    if not available_exposures or not available_outcomes:
        st.warning(
            "Exposure or health outcome variables are unavailable."
        )
        st.stop()

    ## SELECT VARIABLES

    section_heading("Exposure–Outcome Relationship")

    left, right = st.columns(2)

    with left:
        exposure_var = st.selectbox(
            "Select environmental exposure",
            available_exposures
        )

    with right:
        outcome_var = st.selectbox(
            "Select health outcome",
            available_outcomes
        )

    ## SCATTER PLOT

    fig = px.scatter(
        filtered_df,
        x=exposure_var,
        y=outcome_var,
        color="county",
        trendline="ols",
        opacity=0.65,
        title=(
            f"{exposure_var.replace('_', ' ').title()} "
            f"versus {outcome_var.replace('_', ' ').title()}"
        )
    )

    create_chart(fig, 460)

    ## CORRELATION

    section_heading("Correlation Analysis")

    correlation_data = filtered_df[
        [exposure_var, outcome_var]
    ].dropna()

    if len(correlation_data) >= 3:

        correlation = correlation_data[
            exposure_var
        ].corr(
            correlation_data[outcome_var],
            method="pearson"
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            create_kpi(
                "PEARSON CORRELATION",
                format_number(correlation, 3),
                "📊",
                BLUE
            )

        with c2:
            create_kpi(
                "OBSERVATIONS",
                format_number(len(correlation_data), 0),
                "📋",
                GREEN
            )

        with c3:
            create_kpi(
                "EXPOSURE VARIABLE",
                exposure_var.replace("_", " ").upper(),
                "🌫️",
                ORANGE
            )

    ## CORRELATION MATRIX

    section_heading("Environmental and Health Correlation Matrix")

    correlation_columns = (
        available_exposures + available_outcomes
    )

    correlation_matrix = filtered_df[
        correlation_columns
    ].corr()

    fig = px.imshow(
        correlation_matrix,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Pearson Correlation Matrix"
    )

    create_chart(fig, 600)

    ## MULTIVARIABLE REGRESSION

    section_heading("Multivariable Linear Regression")

    st.markdown(
        """
        <div class="dashboard-box">
            <h4>Regression model specification</h4>
            <p>
            The following model explores the relationship between
            a selected health outcome and multiple environmental
            indicators. Available observations are used in the
            fitted model.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    selected_predictors = st.multiselect(
        "Choose environmental predictors",
        available_exposures,
        default=[
            x for x in [
                "pm25_ug_m3",
                "mean_temperature_c",
                "rainfall_mm"
            ]
            if x in available_exposures
        ]
    )

    if selected_predictors:

        try:
            import statsmodels.api as sm

            model_columns = (
                [outcome_var] + selected_predictors
            )

            model_data = (
                filtered_df[model_columns]
                .replace([np.inf, -np.inf], np.nan)
                .dropna()
            )

            if len(model_data) > len(selected_predictors) + 2:

                X = sm.add_constant(
                    model_data[selected_predictors]
                )

                y = model_data[outcome_var]

                model = sm.OLS(
                    y,
                    X
                ).fit()

                model_summary = pd.DataFrame({
                    "Variable": model.params.index,
                    "Coefficient": model.params.values,
                    "Standard Error": model.bse.values,
                    "P-value": model.pvalues.values.round(4),
                    "95% CI Lower": model.conf_int()[0].values,
                    "95% CI Upper": model.conf_int()[1].values
                })

                r1, r2, r3 = st.columns(3)

                with r1:
                    create_kpi(
                        "R-SQUARED",
                        format_number(model.rsquared, 3),
                        "📈",
                        BLUE
                    )

                with r2:
                    create_kpi(
                        "ADJUSTED R-SQUARED",
                        format_number(model.rsquared_adj, 3),
                        "📊",
                        GREEN
                    )

                with r3:
                    create_kpi(
                        "MODEL OBSERVATIONS",
                        format_number(
                            int(model.nobs),
                            0
                        ),
                        "📋",
                        ORANGE
                    )

                st.markdown("#### Regression Coefficients")

                st.dataframe(
                    model_summary,
                    use_container_width=True,
                    hide_index=True
                )

                with st.expander("View full regression summary"):
                    st.text(model.summary().as_text())

            else:
                st.warning(
                    "Insufficient complete observations for this model."
                )

        except ImportError:
            st.error(
                "Install statsmodels using: "
                "python -m pip install statsmodels"
            )

        except Exception as error:
            st.error(f"Regression error: {error}")

    else:
        st.info("Select at least one predictor to fit the model.")


## ============================================================
## 17. METHODOLOGY, DATA SOURCES AND LIMITATIONS
## ============================================================

elif selected_page == "07 | Methodology & Data Sources":

    page_header(
        "Methodology, Data Sources and Limitations",
        "Documentation of data provenance, definitions, analytical "
        "methods, standards and responsible interpretation."
    )

    ## DATA INVENTORY

    section_heading("01. Data Sources and Data Inventory")

    inventory = []

    files_to_check = [
        ("Integrated environmental health data", MAIN_DATA_FILE),
        ("Air quality data", AIR_DATA_FILE),
        ("Climate data", CLIMATE_DATA_FILE),
        ("Population exposure data", POPULATION_DATA_FILE),
        ("Health outcomes data", HEALTH_DATA_FILE),
        ("County reference data", COUNTY_DATA_FILE),
        ("Data dictionary", DICTIONARY_FILE),
        ("Kenya county boundaries", GEOJSON_FILE)
    ]

    for name, path in files_to_check:

        inventory.append({
            "Dataset": name,
            "File": path.name,
            "Available": "Yes" if path.exists() else "No",
            "Size (KB)": (
                round(path.stat().st_size / 1024, 2)
                if path.exists()
                else np.nan
            )
        })

    inventory_df = pd.DataFrame(inventory)

    st.dataframe(
        inventory_df,
        use_container_width=True,
        hide_index=True
    )

    ## DATASET INFORMATION

    section_heading("02. Dataset Structure")

    info1, info2, info3 = st.columns(3)

    with info1:
        create_kpi(
            "TOTAL OBSERVATIONS",
            format_number(len(main_df), 0),
            "📊",
            BLUE
        )

    with info2:
        create_kpi(
            "VARIABLES",
            format_number(len(main_df.columns), 0),
            "📋",
            GREEN
        )

    with info3:
        create_kpi(
            "COUNTIES",
            format_number(main_df["county"].nunique(), 0),
            "📍",
            ORANGE
        )

    st.markdown("#### Dataset date coverage")

    st.write(
        f"Start date: {main_df['month'].min().date()}"
    )

    st.write(
        f"End date: {main_df['month'].max().date()}"
    )

    ## DATA QUALITY

    section_heading("03. Data Quality Assessment")

    missing_data = pd.DataFrame({
        "Variable": main_df.columns,
        "Missing values": main_df.isna().sum().values,
        "Missing percentage": (
            main_df.isna().mean().values * 100
        ).round(2)
    })

    st.dataframe(
        missing_data,
        use_container_width=True,
        hide_index=True
    )

    ## VARIABLE DEFINITIONS

    section_heading("04. Indicator Definitions")

    definitions = {
        "PM2.5": (
            "Fine particulate matter with aerodynamic diameter "
            "of 2.5 micrometres or less."
        ),
        "PM10": (
            "Particulate matter with aerodynamic diameter "
            "of 10 micrometres or less."
        ),
        "NO2": (
            "Nitrogen dioxide, an atmospheric pollutant."
        ),
        "AQI estimate": (
            "An air quality indicator in the dataset. "
            "Its calculation and interpretation should be "
            "verified against the documented source methodology."
        ),
        "Mean temperature": (
            "Mean air temperature in degrees Celsius."
        ),
        "Rainfall": (
            "Rainfall measurement in millimetres."
        ),
        "Relative humidity": (
            "Relative atmospheric humidity expressed as a percentage."
        ),
        "Wind speed": (
            "Wind speed in kilometres per hour."
        ),
        "Population exposure": (
            "An estimated population exposure indicator."
        ),
        "Respiratory consultation rate": (
            "Respiratory consultations per 100,000 population "
            "per year, as defined in the dataset."
        ),
        "Asthma consultation rate": (
            "Asthma consultations per 100,000 population "
            "per year, as defined in the dataset."
        ),
        "Cardiovascular admission rate": (
            "Cardiovascular admissions per 100,000 population "
            "per year, as defined in the dataset."
        )
    }

    definitions_df = pd.DataFrame(
        list(definitions.items()),
        columns=["Indicator", "Definition"]
    )

    st.dataframe(
        definitions_df,
        use_container_width=True,
        hide_index=True
    )

    ## DATA DICTIONARY

    if not dictionary_df.empty:

        section_heading("05. Full Data Dictionary")

        st.dataframe(
            dictionary_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Data Dictionary",
            dictionary_df.to_csv(index=False).encode("utf-8"),
            file_name="kenya_environment_health_data_dictionary.csv",
            mime="text/csv"
        )

    ## STATISTICAL METHODS

    section_heading("06. Statistical Methodology")

    methodology = [
        {
            "Method": "Descriptive statistics",
            "Application": (
                "Means, medians, minimums, maximums, distributions "
                "and summary indicators."
            )
        },
        {
            "Method": "Temporal analysis",
            "Application": (
                "Monthly and annual trends in air quality, climate "
                "and health indicators."
            )
        },
        {
            "Method": "Geospatial analysis",
            "Application": (
                "County-level geographic distribution and "
                "spatial comparisons."
            )
        },
        {
            "Method": "Correlation analysis",
            "Application": (
                "Pearson correlation between environmental "
                "exposures and health indicators."
            )
        },
        {
            "Method": "Linear regression",
            "Application": (
                "Multivariable exploration of selected environmental "
                "indicators and health outcomes."
            )
        },
        {
            "Method": "Population exposure assessment",
            "Application": (
                "Exploration of estimated population exposure "
                "indicators."
            )
        }
    ]

    st.dataframe(
        pd.DataFrame(methodology),
        use_container_width=True,
        hide_index=True
    )

    ## WHO GUIDELINES

    section_heading("07. Environmental Standards and Guidelines")

    who_guidelines = pd.DataFrame({
        "Pollutant": ["PM2.5", "PM10"],
        "WHO annual guideline (µg/m³)": [5, 15]
    })

    st.dataframe(
        who_guidelines,
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        """
        Reference: World Health Organization, 2021 Global Air
        Quality Guidelines.

        <a href="https://www.who.int/publications/i/item/9789240034228"
        target="_blank">Access WHO Global Air Quality Guidelines</a>
        """,
        unsafe_allow_html=True
    )

    ## LIMITATIONS AND ASSUMPTIONS

    section_heading("08. Data Limitations and Assumptions")

    limitations = [
        (
            "Data provenance",
            "The current CSV files were generated using the "
            "project's dataset-generation script. Their measurements "
            "and estimates are illustrative, not verified observations "
            "from Kenyan monitoring stations or health facilities."
        ),
        (
            "Environmental measurements",
            "The current environmental indicators should not be "
            "treated as validated measurements from official "
            "monitoring networks."
        ),
        (
            "Health estimates",
            "The current health indicators are not actual patient "
            "records or verified Ministry of Health facility reports."
        ),
        (
            "Population estimates",
            "Population and exposure estimates require verification "
            "against authoritative population sources."
        ),
        (
            "Temporal aggregation",
            "Monthly measurements should not automatically be "
            "interpreted as annual averages or annual guideline "
            "compliance measurements."
        ),
        (
            "Geographic resolution",
            "County-level data cannot establish patterns at ward, "
            "sub-county or individual level."
        ),
        (
            "Statistical inference",
            "Correlation and regression outputs do not, by themselves, "
            "establish causal relationships."
        ),
        (
            "Ecological inference",
            "County-level associations cannot automatically be "
            "generalized to individual-level relationships."
        )
    ]

    for title, description in limitations:

        st.markdown(
            f"""
            <div class="dashboard-box">
                <h4>{title}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    ## RESPONSIBLE INTERPRETATION

    section_heading("09. Interpretation and Responsible Use")

    st.markdown(
        """
        <div class="dashboard-box">
            <h4>Analytical interpretation</h4>
            <p>
            Environmental exposure and health outcomes may be
            influenced by multiple demographic, socioeconomic,
            behavioural, climatic and healthcare-related factors.
            </p>

            <p>
            Statistical associations should be interpreted in
            consideration of confounding, temporal relationships,
            measurement error, spatial differences and data quality.
            </p>

            <p>
            Findings from this dashboard should be interpreted
            according to the provenance, coverage and methodological
            quality of the underlying datasets.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    ## REFERENCES

    section_heading("10. Institutional Data Sources for Verified Data Integration")

    reference_sources = [
        (
            "World Health Organization",
            "Global air quality guidelines and environmental health resources",
            "https://www.who.int/"
        ),
        (
            "Kenya National Bureau of Statistics",
            "Population, census and statistical publications",
            "https://www.knbs.or.ke/"
        ),
        (
            "Kenya Meteorological Department",
            "Meteorological observations and climate information",
            "https://meteo.go.ke/"
        ),
        (
            "National Environment Management Authority",
            "Environmental monitoring and regulatory information",
            "https://www.nema.go.ke/"
        ),
        (
            "Ministry of Health Kenya",
            "Health statistics, surveillance and health information",
            "https://www.health.go.ke/"
        ),
        (
            "Institute for Health Metrics and Evaluation",
            "Global Burden of Disease estimates and health metrics",
            "https://www.healthdata.org/"
        ),
        (
            "World Bank Data",
            "Environmental, population and development indicators",
            "https://data.worldbank.org/"
        ),
        (
            "geoBoundaries",
            "Administrative geographic boundary datasets",
            "https://www.geoboundaries.org/"
        )
    ]

    reference_df = pd.DataFrame(
        reference_sources,
        columns=[
            "Institution",
            "Data area",
            "Website"
        ]
    )

    st.dataframe(
        reference_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        """
        <div class="info-strip">
            These institutions are potential authoritative sources.
            Their appearance here does not mean that the current
            project datasets were downloaded from them. Record the
            actual dataset, publication, access date and methodology
            when each external source is integrated.
        </div>
        """,
        unsafe_allow_html=True
    )

    ## DOWNLOAD MAIN DATA

    section_heading("11. Data Downloads")

    st.download_button(
        "Download Integrated Dataset",
        main_df.to_csv(index=False).encode("utf-8"),
        file_name="kenya_environment_health_monthly.csv",
        mime="text/csv"
    )


## ============================================================
## 18. GLOBAL FOOTER
## ============================================================

st.markdown(
    """
    <div class="dashboard-footer">
        <strong>DATAQUEST SOLUTIONS</strong><br>
        Kenya Climate Change, Air Pollution and Environmental
        Health Intelligence Dashboard<br>
        <span style="color:#c7d5e0;">
        Data Science | Environmental Epidemiology |
        Geospatial Intelligence | Public Health Analytics
        </span>
        <br><br>
        © DataQuest Solutions
    </div>
    """,
    unsafe_allow_html=True
)
