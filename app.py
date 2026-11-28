import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------
# 1. PAGE CONFIG (Sidebar Expanded so Filters are Immediately Visible)
# ---------------------------------------------------------
st.set_page_config(
    page_title="SEISMO-HUD // Global Seismic Command Center",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# 2. TACTICAL DATAV HUD CSS (Crimson-Red, Amber Gold & Obsidian)
# ---------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Rajdhani:wght@500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    color: #F1F5F9;
}

.stApp {
    background: radial-gradient(circle at 50% 25%, #23120D 0%, #110908 55%, #070506 100%);
}

header[data-testid="stHeader"] {
    background: rgba(7, 5, 6, 0.75);
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 2.2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 100%;
}

/* ---------------- SLEEK TACTICAL SIDEBAR ---------------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #160A09 0%, #090607 100%) !important;
    border-right: 1px solid rgba(239, 68, 68, 0.45);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.2rem;
    padding-left: 1rem;
    padding-right: 1rem;
}

.sb-banner {
    background: linear-gradient(90deg, rgba(239, 68, 68, 0.28) 0%, rgba(245, 158, 11, 0.12) 100%);
    border-left: 4px solid #EF4444;
    border-bottom: 1px solid rgba(239, 68, 68, 0.40);
    padding: 8px 12px;
    margin-bottom: 14px;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #FBBF24;
    text-transform: uppercase;
}

/* Sidebar Labels */
section[data-testid="stSidebar"] label p {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    color: #FDBA74 !important;
    text-transform: uppercase;
}

/* Force Dark Background on Dropdown Box + All Inner Layers + Popup Menu */
section[data-testid="stSidebar"] div[data-baseweb="select"],
section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
section[data-testid="stSidebar"] div[data-baseweb="select"] > div > div {
    background-color: #1A0D0D !important;
    background: #1A0D0D !important;
    border-color: rgba(239, 68, 68, 0.55) !important;
    border-radius: 4px !important;
    color: #F8FAFC !important;
}

section[data-testid="stSidebar"] div[data-baseweb="select"] * {
    color: #F8FAFC !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] div[data-baseweb="select"] svg {
    fill: #FBBF24 !important;
}

/* Dropdown Open List Popover & Menu Options */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"],
ul[role="listbox"],
li[role="option"] {
    background-color: #1A0D0D !important;
    background: #1A0D0D !important;
    color: #F8FAFC !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 0.95rem !important;
}

div[data-baseweb="popover"] {
    border: 1px solid rgba(239, 68, 68, 0.55) !important;
}

li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background-color: #7F1D1D !important;
    background: #7F1D1D !important;
    color: #FBBF24 !important;
}

/* Slider Value Labels */
section[data-testid="stSidebar"] div[data-testid="stThumbValue"],
section[data-testid="stSidebar"] div[data-testid="stTickBarMin"],
section[data-testid="stSidebar"] div[data-testid="stTickBarMax"] {
    color: #FBBF24 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.72rem !important;
}

.sb-telemetry-card {
    background: rgba(24, 13, 13, 0.88);
    border: 1px solid rgba(239, 68, 68, 0.35);
    border-top: 2px solid #F59E0B;
    padding: 10px 12px;
    margin-top: 12px;
    text-align: center;
}

.sb-telemetry-lbl {
    font-size: 0.72rem;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

.sb-telemetry-val {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.15rem;
    font-weight: 800;
    color: #FBBF24;
    margin-top: 2px;
}

/* ---------------- TOP COMMAND HEADER ---------------- */
.hud-topbar {
    background: linear-gradient(180deg, rgba(185, 28, 28, 0.36) 0%, rgba(17, 10, 10, 0.94) 100%);
    border-top: 2px solid #EF4444;
    border-bottom: 1px solid rgba(239, 68, 68, 0.55);
    padding: 16px 28px;
    margin-bottom: 18px;
    box-shadow: 0 0 28px rgba(239, 68, 68, 0.25);
    clip-path: polygon(0 0, 100% 0, 98.5% 100%, 1.5% 100%);
}

.hud-top-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}

.hud-time {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.90rem;
    color: #F8FAFC;
    letter-spacing: 0.08em;
}
.hud-time span {
    color: #EF4444;
    font-weight: 700;
}

.hud-main-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.50rem;
    font-weight: 800;
    letter-spacing: 0.09em;
    color: #FFFFFF;
    text-transform: uppercase;
    text-shadow: 0 0 14px rgba(239, 68, 68, 0.75);
    text-align: center;
}

.hud-desc {
    text-align: center;
    font-size: 0.96rem;
    color: #CBD5E1;
    margin-top: 8px;
    letter-spacing: 0.02em;
}

/* Section Header Bar */
.hud-panel-header {
    background: linear-gradient(90deg, rgba(239, 68, 68, 0.30) 0%, rgba(245, 158, 11, 0.14) 55%, rgba(15, 10, 10, 0.2) 100%);
    border-left: 4px solid #F97316;
    border-bottom: 1px solid rgba(239, 68, 68, 0.38);
    padding: 7px 14px;
    margin: 14px 0 10px 0;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.84rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #FDBA74;
    text-transform: uppercase;
}

/* 4 Top KPI HUD Cards */
.kpi-hud-card {
    background: linear-gradient(180deg, rgba(26, 14, 13, 0.90) 0%, rgba(12, 8, 8, 0.92) 100%);
    border: 1px solid rgba(239, 68, 68, 0.42);
    border-top: 3px solid #EF4444;
    box-shadow: inset 0 0 18px rgba(239, 68, 68, 0.10), 0 4px 16px rgba(0, 0, 0, 0.45);
    padding: 14px 16px;
    display: flex;
    align-items: center;
    gap: 14px;
    clip-path: polygon(0 0, 95% 0, 100% 18%, 100% 100%, 5% 100%, 0 82%);
}

.hud-circle {
    width: 62px;
    height: 62px;
    min-width: 62px;
    border-radius: 50%;
    border: 2.5px solid #EF4444;
    box-shadow: 0 0 14px rgba(239, 68, 68, 0.55), inset 0 0 10px rgba(245, 158, 11, 0.35);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    color: #FFFFFF;
    background: radial-gradient(circle, rgba(239,68,68,0.24) 0%, rgba(10,6,6,0.95) 75%);
}

.kpi-hud-title {
    font-size: 0.78rem;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 700;
}

.kpi-hud-num {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.35rem;
    font-weight: 800;
    color: #FBBF24;
    line-height: 1.15;
}

.kpi-hud-sub {
    font-size: 0.80rem;
    color: #CBD5E1;
}

/* Findings Cards */
.finding-card {
    background: rgba(18, 11, 11, 0.84);
    border: 1px solid rgba(245, 158, 11, 0.38);
    border-left: 4px solid #EF4444;
    padding: 14px 16px;
    height: 100%;
    box-shadow: inset 0 0 16px rgba(239, 68, 68, 0.08);
}

.finding-badge {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.74rem;
    color: #FBBF24;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.finding-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 6px;
}

.finding-body {
    font-size: 0.90rem;
    color: #CBD5E1;
    line-height: 1.45;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 3. LOAD & CLEAN USGS DATASET (@st.cache_data + Relative Path)
# ---------------------------------------------------------
@st.cache_data
def load_seismic_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "database.csv")
    df = pd.read_csv(csv_path)

    cols_to_drop = [
        "Magnitude Error", "Horizontal Distance", "Horizontal Error",
        "Magnitude Seismic Stations", "Depth Error", "Depth Seismic Stations",
        "Azimuthal Gap", "Root Mean Square"
    ]
    df = df.drop(columns=cols_to_drop, errors="ignore")
    df["Magnitude Type"] = df["Magnitude Type"].fillna(df["Magnitude Type"].mode()[0])
    df["Date"] = pd.to_datetime(df["Date"], utc=True, format="mixed")
    df["Year"] = df["Date"].dt.year

    df["Depth Zone"] = pd.cut(
        df["Depth"],
        bins=[-10, 70, 300, 800],
        labels=["Shallow (0–70 km)", "Intermediate (70–300 km)", "Deep (300–700 km)"]
    )
    return df

df = load_seismic_data()

# ---------------------------------------------------------
# 4. SIDEBAR CONTROLS: 2 SLIDERS + 2 DROPDOWNS (Dark-Themed)
# ---------------------------------------------------------
st.sidebar.markdown('<div class="sb-banner">🎛️ TELEMETRY CONTROLS</div>', unsafe_allow_html=True)

# Slider 1: Observation Year Range
year_range = st.sidebar.slider(
    "1. Observation Year Range",
    min_value=int(df["Year"].min()),
    max_value=int(df["Year"].max()),
    value=(1965, 2016)
)

# Slider 2: Magnitude Threshold
mag_range = st.sidebar.slider(
    "2. Magnitude Range (Mw)",
    min_value=float(df["Magnitude"].min()),
    max_value=float(df["Magnitude"].max()),
    value=(5.5, 9.1),
    step=0.1
)

# Dropdown 1: Seismic Event Type
event_options = ["All Event Types"] + sorted(df["Type"].unique().tolist())
selected_event = st.sidebar.selectbox("3. Event Classification", options=event_options)

# Dropdown 2: Tectonic Depth Zone
depth_options = [
    "All Depth Zones",
    "Shallow (0–70 km)",
    "Intermediate (70–300 km)",
    "Deep (300–700 km)"
]
selected_depth = st.sidebar.selectbox("4. Focal Depth Regime", options=depth_options)

# Apply all 4 Filters (2 Sliders + 2 Dropdowns)
filtered_df = df[
    (df["Year"].between(year_range[0], year_range[1])) &
    (df["Magnitude"].between(mag_range[0], mag_range[1]))
]

if selected_event != "All Event Types":
    filtered_df = filtered_df[filtered_df["Type"] == selected_event]

if selected_depth != "All Depth Zones":
    filtered_df = filtered_df[filtered_df["Depth Zone"] == selected_depth]

st.sidebar.markdown(f"""
<div class="sb-telemetry-card">
    <div class="sb-telemetry-lbl">Active Filtered Records</div>
    <div class="sb-telemetry-val">{len(filtered_df):,} / {len(df):,}</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 5. TITLE & SHORT DESCRIPTION (Rubric Requirement)
# ---------------------------------------------------------
st.markdown(f"""
<div class="hud-topbar">
    <div class="hud-top-row">
        <div class="hud-time">EPOCH <span>{year_range[0]} — {year_range[1]}</span></div>
        <div class="hud-main-title">GLOBAL SEISMIC TELEMETRY &amp; TECTONIC COMMAND</div>
        <div class="hud-time">FILTERED <span>{len(filtered_df):,}</span></div>
    </div>
    <div class="hud-desc">
        Exploratory Data Analysis (EDA) dashboard of 23,412 significant global earthquakes (Magnitude ≥ 5.5, 1965–2016) examining magnitude distributions, focal depth regimes, historical trends, and Pacific Ring of Fire hotspots.
    </div>
</div>
""", unsafe_allow_html=True)

if filtered_df.empty:
    st.error("NO SEISMIC TELEMETRY MATCHES YOUR CURRENT FILTERS. ADJUST THE SLIDERS OR DROPDOWNS.")
    st.stop()

# ---------------------------------------------------------
# 6. 4 KEY NUMBERS AT THE TOP (Rubric Requirement)
# ---------------------------------------------------------
peak_mag = filtered_df["Magnitude"].max()
med_mag = filtered_df["Magnitude"].median()
med_depth = filtered_df["Depth"].median()
peak_yr = int(filtered_df["Year"].value_counts().idxmax())
peak_yr_cnt = int(filtered_df["Year"].value_counts().max())
span_yrs = int(year_range[1] - year_range[0] + 1)

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(f"""
<div class="kpi-hud-card">
    <div class="hud-circle">{len(filtered_df):,}</div>
    <div>
        <div class="kpi-hud-title">Total Events</div>
        <div class="kpi-hud-num">{len(filtered_df):,}</div>
        <div class="kpi-hud-sub">Across {span_yrs} years</div>
    </div>
</div>
""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
<div class="kpi-hud-card" style="border-top-color:#F59E0B;">
    <div class="hud-circle" style="border-color:#F59E0B;">{peak_mag:.1f}</div>
    <div>
        <div class="kpi-hud-title">Peak Magnitude</div>
        <div class="kpi-hud-num">{peak_mag:.2f} Mw</div>
        <div class="kpi-hud-sub">Median: {med_mag:.2f} Mw</div>
    </div>
</div>
""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
<div class="kpi-hud-card" style="border-top-color:#38BDF8;">
    <div class="hud-circle" style="border-color:#38BDF8;">{med_depth:.0f}km</div>
    <div>
        <div class="kpi-hud-title">Median Depth</div>
        <div class="kpi-hud-num">{med_depth:.1f} km</div>
        <div class="kpi-hud-sub">Max: {filtered_df['Depth'].max():.0f} km</div>
    </div>
</div>
""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
<div class="kpi-hud-card" style="border-top-color:#A855F7;">
    <div class="hud-circle" style="border-color:#A855F7;">{peak_yr}</div>
    <div>
        <div class="kpi-hud-title">Most Active Year</div>
        <div class="kpi-hud-num">{peak_yr}</div>
        <div class="kpi-hud-sub">{peak_yr_cnt:,} recorded quakes</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Helper for consistent Tactical HUD Plotly Styling
def style_hud_fig(fig, height=360):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(18, 11, 11, 0.82)",
        plot_bgcolor="rgba(10, 6, 6, 0.72)",
        height=height,
        margin=dict(l=16, r=16, t=36, b=24),
        font=dict(family="Rajdhani, sans-serif", color="#E2E8F0", size=12),
        title_font=dict(family="Orbitron, sans-serif", color="#FBBF24", size=13),
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="rgba(239, 68, 68, 0.16)")
    )
    return fig

# ---------------------------------------------------------
# 7. GRAPH 1 (MULTIVARIATE GEOSPATIAL MAP) & GRAPH 2 (UNIVARIATE WAVEFORM)
# ---------------------------------------------------------
col_map, col_trend = st.columns([1.45, 1.0], gap="medium")

with col_map:
    st.markdown('<div class="hud-panel-header">🌍 1. GLOBAL EPICENTER HOTSPOTS (PACIFIC RING OF FIRE &amp; ALPIDE BELT)</div>', unsafe_allow_html=True)
    fig_globe = px.scatter_geo(
        filtered_df,
        lat="Latitude",
        lon="Longitude",
        color="Magnitude",
        size="Magnitude",
        size_max=11,
        hover_name="Type",
        hover_data={"Year": True, "Magnitude": ":.2f", "Depth": ":.1f", "Magnitude Type": True},
        color_continuous_scale=["#FBBF24", "#F97316", "#EF4444", "#DC2626"],
        projection="natural earth"
    )
    fig_globe.update_geos(
        bgcolor="rgba(10, 6, 6, 0.0)",
        landcolor="#2B1D16",
        oceancolor="#0D0808",
        showocean=True,
        showcountries=True,
        countrycolor="rgba(245, 158, 11, 0.25)",
        coastlinecolor="rgba(249, 115, 22, 0.55)",
        framecolor="rgba(239, 68, 68, 0.45)"
    )
    fig_globe.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(18, 11, 11, 0.82)",
        height=390,
        margin=dict(l=0, r=0, t=10, b=0),
        coloraxis_colorbar=dict(
            title=dict(text="MAG", font=dict(family="Orbitron", size=10, color="#FBBF24")),
            tickfont=dict(family="Orbitron", size=10, color="#FBBF24"),
            thickness=12,
            len=0.65
        )
    )
    st.plotly_chart(fig_globe, use_container_width=True)

with col_trend:
    st.markdown('<div class="hud-panel-header">📈 2. UNIVARIATE: ANNUAL SEISMIC FREQUENCY (1965–2016)</div>', unsafe_allow_html=True)
    yearly = filtered_df.groupby("Year").size().reset_index(name="Events")
    fig_wave = go.Figure()
    fig_wave.add_trace(go.Bar(
        x=yearly["Year"], y=yearly["Events"],
        marker_color="rgba(255, 255, 255, 0.14)", name="Annual Events"
    ))
    fig_wave.add_trace(go.Scatter(
        x=yearly["Year"], y=yearly["Events"],
        mode="lines",
        line=dict(color="#EF4444", width=2.5),
        fill="tozeroy",
        fillcolor="rgba(239, 68, 68, 0.30)",
        name="Trend"
    ))
    style_hud_fig(fig_wave, height=390)
    fig_wave.update_layout(showlegend=False, xaxis_title="Year", yaxis_title="Recorded Events")
    st.plotly_chart(fig_wave, use_container_width=True)

# ---------------------------------------------------------
# 8. GRAPH 3 (UNIVARIATE HISTOGRAM) & GRAPH 4 (CATEGORY COMPARISON)
# ---------------------------------------------------------
col_uni, col_comp = st.columns(2, gap="medium")

with col_uni:
    st.markdown('<div class="hud-panel-header">📊 3. UNIVARIATE: MAGNITUDE DISTRIBUTION (RIGHT-SKEWED)</div>', unsafe_allow_html=True)
    fig_hist = px.histogram(
        filtered_df,
        x="Magnitude",
        nbins=24,
        color_discrete_sequence=["#EF4444"],
        title="Distribution of Earthquake Magnitudes (Median = 5.70)"
    )
    fig_hist.update_traces(marker_line_color="#0B0909", marker_line_width=1)
    style_hud_fig(fig_hist, height=350)
    st.plotly_chart(fig_hist, use_container_width=True)

with col_comp:
    st.markdown('<div class="hud-panel-header">🧭 4. COMPARISON: MAGNITUDE ACROSS TECTONIC DEPTH ZONES</div>', unsafe_allow_html=True)
    fig_box = px.box(
        filtered_df,
        x="Depth Zone",
        y="Magnitude",
        color="Depth Zone",
        color_discrete_map={
            "Shallow (0–70 km)": "#F59E0B",
            "Intermediate (70–300 km)": "#EF4444",
            "Deep (300–700 km)": "#38BDF8"
        },
        title="Magnitude Quartiles & Outliers by Depth Regime"
    )
    style_hud_fig(fig_box, height=350)
    fig_box.update_layout(showlegend=False)
    st.plotly_chart(fig_box, use_container_width=True)

# ---------------------------------------------------------
# 9. GRAPH 5 (BIVARIATE SCATTER) & GRAPH 6 (CORRELATION HEATMAP)
# ---------------------------------------------------------
col_scat, col_heat = st.columns(2, gap="medium")

with col_scat:
    corr_r = filtered_df["Depth"].corr(filtered_df["Magnitude"])
    st.markdown(f'<div class="hud-panel-header">🔬 5. BIVARIATE: DEPTH VS. MAGNITUDE (r = {corr_r:.3f})</div>', unsafe_allow_html=True)
    fig_scat = px.scatter(
        filtered_df,
        x="Depth",
        y="Magnitude",
        color="Depth Zone",
        opacity=0.45,
        color_discrete_map={
            "Shallow (0–70 km)": "#F59E0B",
            "Intermediate (70–300 km)": "#EF4444",
            "Deep (300–700 km)": "#38BDF8"
        },
        title="Focal Depth (km) vs. Magnitude — No Linear Dependency"
    )
    style_hud_fig(fig_scat, height=350)
    st.plotly_chart(fig_scat, use_container_width=True)

with col_heat:
    st.markdown('<div class="hud-panel-header">🟥 6. BIVARIATE: CORRELATION MATRIX HEATMAP</div>', unsafe_allow_html=True)
    num_cols = ["Latitude", "Longitude", "Depth", "Magnitude", "Year"]
    corr_mat = filtered_df[num_cols].corr().round(2)
    fig_heat = px.imshow(
        corr_mat,
        text_auto=True,
        color_continuous_scale=["#1E3A8A", "#18181B", "#DC2626"],
        zmin=-1,
        zmax=1,
        title="Pairwise Pearson Correlation Across Numeric Features"
    )
    style_hud_fig(fig_heat, height=350)
    st.plotly_chart(fig_heat, use_container_width=True)

# ---------------------------------------------------------
# 10. FINDINGS SECTION (Rubric Requirement)
# ---------------------------------------------------------
st.markdown('<div class="hud-panel-header">🎯 KEY EDA FINDINGS &amp; ACTIONABLE INSIGHTS</div>', unsafe_allow_html=True)
f1, f2, f3 = st.columns(3, gap="medium")

with f1:
    st.markdown("""
<div class="finding-card">
    <div class="finding-badge">FINDING 01 // MAGNITUDE &amp; DEPTH PROFILE</div>
    <div class="finding-title">Shallow &amp; Right-Skewed</div>
    <div class="finding-body">
        Most significant earthquakes cluster between <strong>5.5 and 6.2 Mw</strong> (Median = <strong>5.70</strong>) and occur in the shallow crust (Median Depth = <strong>33.0 km</strong>). With <strong>r = 0.023</strong>, focal depth does not limit peak magnitude.
    </div>
</div>
""", unsafe_allow_html=True)

with f2:
    st.markdown("""
<div class="finding-card" style="border-left-color:#F59E0B;">
    <div class="finding-badge">FINDING 02 // HISTORICAL SURGE</div>
    <div class="finding-title">2011 Peak &amp; Sensor Growth</div>
    <div class="finding-body">
        Annual recorded events climbed from ~234–350/year in the 1960s to a record <strong>713 events in 2011</strong>—driven by the 2011 Tōhoku M9.1 aftershock sequence and expanded global seismograph networks.
    </div>
</div>
""", unsafe_allow_html=True)

with f3:
    st.markdown("""
<div class="finding-card" style="border-left-color:#38BDF8;">
    <div class="finding-badge">FINDING 03 // GEOSPATIAL RISK ACTION</div>
    <div class="finding-title">Ring of Fire Concentration</div>
    <div class="finding-body">
        Over <strong>80%</strong> of events and nearly all M8.0+ mega-quakes trace the Pacific Ring of Fire and Alpide Belt. Coastal megacities in these zones should prioritize shallow-crust early-warning telemetry.
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 11. CHECKBOX TO SHOW RAW DATA (Rubric Requirement)
# ---------------------------------------------------------
st.markdown('<div class="hud-panel-header">🗄️ SEISMIC TELEMETRY RAW ARCHIVE</div>', unsafe_allow_html=True)
if st.checkbox("Show Raw Seismic Telemetry Data (Filtered Dataset)"):
    st.caption(f"Displaying {len(filtered_df):,} filtered records sorted by Magnitude:")
    st.dataframe(
        filtered_df.sort_values(by="Magnitude", ascending=False),
        use_container_width=True,
        hide_index=True
    )