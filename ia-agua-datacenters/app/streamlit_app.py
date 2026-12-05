"""AI and water: European data centres in water-stressed basins (Streamlit dashboard)."""
from pathlib import Path

import geopandas as gpd
import pandas as pd
import pydeck as pdk
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]          # the ia-agua-datacenters folder

st.set_page_config(page_title="AI and water: European data centres", layout="wide")


# ---------- Data ----------
@st.cache_data
def load_sites() -> pd.DataFrame:
    gdf = gpd.read_parquet(ROOT / "data" / "processed" / "datacenters_risk.parquet")
    df = pd.DataFrame(gdf.drop(columns="geometry"))
    df["name"] = df["name"].fillna("(unnamed site)")
    df["operators"] = df["operators"].fillna("unknown")
    return df

sites = load_sites()

SCENARIOS = {                       # label shown to the user -> Aqueduct category column
    "Today (baseline)": "bws_cat",
    "2030 – optimistic": "opt30_ws_x_c",
    "2030 – business as usual": "bau30_ws_x_c",
    "2030 – pessimistic": "pes30_ws_x_c",
    "2050 – optimistic": "opt50_ws_x_c",
    "2050 – business as usual": "bau50_ws_x_c",
    "2050 – pessimistic": "pes50_ws_x_c",
}
CATEGORIES = {                      # Aqueduct category -> (label, RGB colour)
    0: ("Low (<10%)", [255, 255, 178]),
    1: ("Low–medium (10–20%)", [254, 204, 92]),
    2: ("Medium–high (20–40%)", [253, 141, 60]),
    3: ("High (40–80%)", [240, 59, 32]),
    4: ("Extremely high (>80%)", [189, 0, 38]),
}


# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
scenario = st.sidebar.selectbox("Water stress scenario", list(SCENARIOS))
countries = st.sidebar.multiselect("Countries (empty = all)", sorted(sites["country"].unique()))
statuses = st.sidebar.multiselect(
    "Status", ["existing", "under_construction", "planned"],
    default=["existing", "under_construction", "planned"],
)

cat_col = SCENARIOS[scenario]
view = sites[sites["status"].isin(statuses)]
if countries:
    view = view[view["country"].isin(countries)]
view = view.copy()
view["stress_label"] = view[cat_col].map({k: v[0] for k, v in CATEGORIES.items()}).fillna("No data")
view["color"] = view[cat_col].apply(lambda c: CATEGORIES.get(c, (None, [150, 150, 150]))[1])


# ---------- Header and key numbers ----------
st.title("AI and water: European data centres in water-stressed basins")
st.caption("Data centre sites from OpenStreetMap · water stress from WRI Aqueduct 4.0 · "
           "heat from ERA5-Land (Google Earth Engine)")

high = view[cat_col] >= 3
c1, c2, c3 = st.columns(3)
c1.metric("Data centre sites", f"{len(view):,}")
c2.metric(f"In high or extremely high water stress ({scenario})",
          f"{high.mean():.0%}" if len(view) else "–", help="Aqueduct category ≥ 3: more than 40% of available water is used")
c3.metric("Median hot days per year (>30 °C, 2021–2025)",
          f"{view['hot_days_recent'].median():.1f}" if len(view) else "–")


# ---------- Map ----------
layer = pdk.Layer(
    "ScatterplotLayer",
    data=view,
    get_position=["lon", "lat"],
    get_fill_color="color",
    get_radius=3000,
    radius_min_pixels=4,
    stroked=True,
    get_line_color=[60, 60, 60],
    line_width_min_pixels=1,
    pickable=True,
)
tooltip = {
    "html": "<b>{name}</b><br/>{country} · {operators}<br/>"
            "Water stress: {stress_label}<br/>Hot days/year (2021–25): {hot_days_recent}<br/>"
            "Risk rank: {risk_rank} of 1120",
    "style": {"fontSize": "13px"},
}
st.pydeck_chart(pdk.Deck(
    layers=[layer],
    initial_view_state=pdk.ViewState(latitude=50, longitude=10, zoom=3.3),
    tooltip=tooltip,
))

# Legend (the map colours need a key)
legend = " ".join(
    f"<span style='display:inline-block;width:12px;height:12px;background:rgb{tuple(rgb)};"
    f"border:1px solid #555;margin:0 4px 0 12px;vertical-align:middle'></span>{label}"
    for label, rgb in CATEGORIES.values()
)
st.markdown(f"**Water stress:** {legend}", unsafe_allow_html=True)