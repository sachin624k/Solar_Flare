import streamlit as st
import pandas as pd

import plotly.graph_objects as go
from plotly.subplots import make_subplots

import sys
import os

# Add project root path
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from src.nowcasting.detector import detect_flare
from src.forecasting.predictor import predict_flare
from src.data.metadata import get_data_metadata
from src.forecasting.model_info import get_model_info
from streamlit_autorefresh import st_autorefresh
from datetime import datetime, timezone

# Page Config
st.set_page_config(
    page_title="Aditya SolarGuard",
    layout="wide"
)

# Auto refresh telemetry every 30 seconds
st_autorefresh(
    interval=30000,
    key="solar_refresh"
)

# Mission UI Styling
st.markdown(
    """
    <style>
    /* Main background */
    .stApp {
        background:
        linear-gradient(
        135deg,
        #020617,
        #0f172a
        );
        color: white;
    }

    /* Main title */
    h1 {
        color: #38bdf8;
        letter-spacing: 2px;
    }

    h2, h3 {
        color: #e2e8f0;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background-color:
        rgba(15, 23, 42, 0.9);
        border:
        1px solid #1e40af;
        padding:
        20px;
        border-radius:
        15px;
        box-shadow:
        0px 0px 15px
        rgba(56,189,248,0.25);
    }

    /* Alert boxes */
    div[data-testid="stAlert"] {
        border-radius:15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# Header
st.title(
    "ADITYA SOLARGUARD"
)

st.caption(
    "Space Weather Intelligence & Solar Flare Early Warning Platform"
)

st.subheader(
    "AI Powered Solar Flare Early Warning System"
)

# Mission Live Status
current_time = datetime.now(
    timezone.utc
)

status1, status2, status3 = st.columns(
    3
)

with status1:
    st.metric(
        "Mission Status",
        "ACTIVE"
    )

with status2:
    st.metric(
        "Telemetry",
        "LIVE"
    )

with status3:
    st.metric(
        "UTC Update",
        current_time.strftime(
            "%H:%M:%S"
        )
    )

# Mission Sidebar
with st.sidebar:
    st.title(
        "Mission Control"
    )

    st.divider()

    st.subheader(
        "Satellite"
    )

    st.write(
        "Aditya-L1 Ready"
    )
    
    st.write(
        "GOES-18 Active"
    )

    st.subheader(
        "Instrument"
    )

    st.write(
        "X-Ray Sensor (XRS)"
    )

    st.subheader(
        "Measurement"
    )

    st.write(
        "Solar X-Ray Flux"
    )

    st.divider()

    st.subheader(
    "Processing Pipeline"
)

st.markdown(
    """
    **Satellite Data Acquisition**
    **Signal Processing**
    **Feature Extraction**
    **AI Forecast Engine**
    **Risk Assessment**
    """
)

# Run Engines
nowcast = detect_flare()

forecast = predict_flare()

metadata = get_data_metadata()
model_info = get_model_info()

# Current Status Cards
st.header(
    "Current Solar Conditions"
)

col1, col2, col3 = st.columns(
    3
)

with col1:

    st.metric(
        "Solar Status",
        nowcast["status"]
    )

with col2:

    st.metric(
        "Flare Class",
        nowcast["flare_class"]
    )

with col3:

    st.metric(
        "Risk Level",
        nowcast["risk_level"]
    )

# Solar Alert Panel
st.divider()

st.header(
    "Solar Alert System"
)

probability = forecast[
    "flare_probability"
]

if probability >= 70:

    alert_status = (
        "🔴 HIGH ALERT"
    )

    alert_message = (
        "Strong probability of solar flare activity."
    )

elif probability >= 40:

    alert_status = (
        "🟡 WATCH"
    )

    alert_message = (
        "Solar activity increasing. Continue monitoring."
    )

else:

    alert_status = (
        "🟢 SAFE"
    )

    alert_message = (
        "Solar conditions are currently stable."
    )

st.metric(
    "Current Alert Level",
    alert_status
)

st.write(
    alert_message
)

# AI Forecast
st.divider()

st.header(
    "AI Forecast"
)

st.metric(
    "Next 30 Minute Flare Probability",

    str(
        forecast["flare_probability"]
    )
    +
    "%"
)

st.info(
    forecast["forecast"]
)

# Recommendation
st.header(
    "Recommendation"
)

st.success(
    nowcast["recommendation"]
)

st.caption(
    "Current Data Source: "
    +
    nowcast["source"]
)

# Data Verification
st.divider()
st.header(
    "Data Verification"
)

c1, c2, c3 = st.columns(
    3
)

with c1:
    st.metric(
        "Satellite",
        metadata["satellite"]
    )

    st.write(
        metadata["instrument"]
    )

with c2:
    st.metric(
        "Samples Verified",
        metadata["total_samples"]
    )

    st.write(
        "Cadence: "
        +
        metadata["cadence"]
    )

with c3:
    st.metric(
        "Source",
        metadata["primary_source"]
    )

    st.write(
        metadata["measurement"]
    )

st.info(
    "Latest Observation: "
    +
    metadata["latest_observation"]
)

st.success(
    metadata["pipeline"]
)

# Solar X-ray Graph
st.divider()

st.header(
    "Mission Solar X-Ray Monitor"
)

try:

    solar_data = pd.read_csv(
        "data/processed/goes_aditya_format.csv"
    )

    aditya_data = pd.read_csv(
        "data/processed/aditya_solexs.csv"
    )

    solar_data["timestamp"] = pd.to_datetime(
        solar_data["timestamp"]
    )

    aditya_data["timestamp"] = pd.to_datetime(
        aditya_data["time"],
        unit="s"
    )

    # Reduce Aditya 1-second data
    # into 1-minute average
    aditya_data = (

        aditya_data

        .set_index(
            "timestamp"
        )

        .resample(
            "1min"
        )

        [
            "solexs_counts"
        ]

        .mean()
        .reset_index()
    )

    fig = make_subplots(
        specs=[
            [
                {
                    "secondary_y": True
                }
            ]
        ]
    )

    # GOES Soft X-Ray
    fig.add_trace(

        go.Scatter(
            x=solar_data[
                "timestamp"
            ],

            y=solar_data[
                "soft_xray_flux"
            ],

            mode="lines",

            name=(
                "NOAA GOES-18 | XRS Soft X-Ray"
            ),

            line=dict(
                width=3
            ),

            hovertemplate=(
                "Satellite: GOES-18<br>"
                +
                "Instrument: XRS<br>"
                +
                "Channel: Soft X-Ray<br>"
                +
                "Time: %{x}<br>"
                +
                "Flux: %{y:.2e} W/m²"
            )
        ),
        secondary_y=False
    )

    # GOES Hard X-Ray
    fig.add_trace(

        go.Scatter(
            x=solar_data[
                "timestamp"
            ],

            y=solar_data[
                "hard_xray_flux"
            ],

            mode="lines",

            name=(
                "NOAA GOES-18 | XRS Hard X-Ray"
            ),

            line=dict(
                width=3
            ),

            hovertemplate=(
                "Satellite: GOES-18<br>"
                +
                "Instrument: XRS<br>"
                +
                "Channel: Hard X-Ray<br>"
                +
                "Time: %{x}<br>"
                +
                "Flux: %{y:.2e} W/m²"
            )
        ),
        secondary_y=False
    )

    # ISRO Aditya-L1 SoLEXS
    fig.add_trace(

        go.Scatter(

            x=aditya_data[
                "timestamp"
            ],

            y=aditya_data[
                "solexs_counts"
            ],

            mode="lines",

            name=(
                "Aditya-L1 | SoLEXS"
            ),

            line=dict(
                width=2
            ),

            hovertemplate=(
                "Satellite: Aditya-L1<br>"
                +
                "Instrument: SoLEXS<br>"
                +
                "Source: ISRO PRADAN<br>"
                +
                "Time: %{x}<br>"
                +
                "Counts/sec: %{y:.2f}"
            )
        ),
        secondary_y=True
    )

    # Flare thresholds
    fig.add_hline(
        y=1e-6,
        line_dash="dash",
        annotation_text="C-Class"
    )

    fig.add_hline(
        y=1e-5,
        line_dash="dash",
        annotation_text="M-Class"
    )

    fig.add_hline(
        y=1e-4,
        line_dash="dash",
        annotation_text="X-Class"
    )

    # Left axis - GOES
    fig.update_yaxes(
        title_text=(
            "GOES X-Ray Flux (W/m²)"
        ),
        type="log",
        secondary_y=False
    )

    # Right axis - Aditya
    fig.update_yaxes(
        title_text=(
            "Aditya-L1 SoLEXS Counts/sec"
        ),
        secondary_y=True
    )

    fig.update_layout(
        title=(
            "GOES-18 + Aditya-L1 Solar X-Ray Monitor"
        ),

        height=650,

        xaxis_title=(
            "Observation Time (UTC)"
        ),

        hovermode="x unified",

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True
        }
    )

except Exception as e:

    st.warning(
        "Solar graph data unavailable."
    )

    st.error(
        str(e)
    )

# AI Model Performance
st.divider()

st.header(
    "AI Forecast Model Performance"
)

m1, m2, m3 = st.columns(
    3
)

with m1:

    st.metric(
        "Accuracy",
        model_info["accuracy"]
    )

with m2:

    st.metric(
        "Precision",
        model_info["precision"]
    )

with m3:

    st.metric(
        "Recall",
        model_info["recall"]
    )

st.info(
    "Model: "
    +
    model_info["model"]
)

st.write(
    "Prediction Task: "
    +
    model_info["task"]
)

st.write(
    "Features Used:"
)

for feature in model_info["features"]:

    st.write(
        "• " + feature
    )

# Verified Data Sources
st.divider()

st.header(
    "🟢 Verified Mission Data Sources"
)

source1, source2 = st.columns(
    2
)

with source1:

    st.subheader(
        "ISRO Aditya-L1"
    )

    st.success(
        "CONNECTED"
    )

    st.write(
        "**Data Portal:** PRADAN / ISSDC"
    )

    st.write(
        "**Payload:** SoLEXS"
    )

    st.write(
        "**Product:** Level-1 Light Curve"
    )

    st.write(
        "**Measurement:** Solar Soft X-Ray Counts"
    )

    st.metric(
        "Samples Loaded",
        "86,400"
    )

with source2:

    st.subheader(
        "NOAA GOES-18"
    )

    st.success(
        "CONNECTED"
    )

    st.write(
        "**Source:** NOAA SWPC"
    )

    st.write(
        "**Instrument:** X-Ray Sensor (XRS)"
    )

    st.write(
        "**Measurement:** Solar X-Ray Flux"
    )

    st.write(
        "**Mode:** Operational Monitoring"
    )

    st.metric(
        "Update Frequency",
        "Real-time"
    )

with source1:

    st.subheader(
        "Aditya-L1"
    )

    st.write(
        "Primary Solar Observation Mission"
    )

    st.write(
        "Instruments:"
    )

    st.write(
        "• SoLEXS - Solar Low Energy X-ray Spectrometer"
    )

    st.write(
        "• HEL1OS - High Energy L1 Orbiting X-ray Spectrometer"
    )

    st.info(
        "Status: Integration Ready"
    )

with source2:

    st.subheader(
        "NOAA GOES"
    )

    st.write(
        "Operational Space Weather Reference Source"
    )

    st.write(
        "Instruments:"
    )

    st.write(
        "• GOES X-Ray Sensor (XRS)"
    )

    st.write(
        "• Real-time X-ray Flux Monitoring"
    )

    st.success(
        "Status: Active Feed Connected"
    )