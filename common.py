"""Loading and chart style used by every page."""
import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from features import DATA_FILE
from lang import rtl_chart, t

HERE = Path(__file__).resolve().parent
GROUPS = {1: "Healthy", 2: "Benign disease", 3: "Pancreatic cancer"}
COLORS = {"Healthy": "#1F6B5C", "Benign disease": "#D9942B", "Pancreatic cancer": "#A3154F"}
NAMES = {"age": "Age", "sex": "Sex", "plasma_CA19_9": "CA19-9 (blood)", "creatinine": "Creatinine", "LYVE1": "LYVE1", "REG1B": "REG1B",
         "TFF1": "TFF1", "REG1A": "REG1A"}
PLAIN = {"displayModeBar": False}
AR_FONT = "IBM Plex Sans Arabic"
AR_GROUPS = {"Healthy": "سليم", "Benign disease": "مرض حميد", "Pancreatic cancer": "سرطان البنكرياس"}


def group_name(group):
    return t(group, AR_GROUPS[group])


def value_name(column):
    """Age, sex and creatinine have Arabic words. The other markers are known by their codes."""
    return t(NAMES[column], {"age": "العمر", "sex": "النوع", "plasma_CA19_9": "CA19-9 (دم)", "creatinine": "الكرياتينين"}.get(column, NAMES[column]))


@st.cache_resource
def models():
    return joblib.load(HERE / "models.joblib")


@st.cache_data
def metrics():
    return json.loads((HERE / "metrics.json").read_text())


@st.cache_data
def patients():
    df = pd.read_csv(HERE / DATA_FILE)
    df["Group"] = df["diagnosis"].map(GROUPS)
    return df


@st.cache_data
def test_patients():
    return pd.read_csv(HERE / "test_patients.csv")


def style(fig, height=360):
    fig.update_layout(height=height, margin=dict(l=10, r=10, t=50, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      font=dict(family="Figtree, sans-serif", color="#33202A", size=14), title_font_size=17)
    fig.update_xaxes(gridcolor="#F0DCE5", zeroline=False)
    fig.update_yaxes(gridcolor="#F0DCE5", zeroline=False)
    return rtl_chart(fig, AR_FONT)
