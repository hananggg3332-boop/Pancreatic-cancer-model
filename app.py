import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import base64
import os
from style import apply_pink_theme

st.set_page_config(
    page_title="PancreaPredict AI",
    page_icon="🩺",
    layout="wide"
)

apply_pink_theme()

st.markdown("""
<style>
@keyframes floatPancreas {
    0% { transform: translateY(0px) scale(1); }
    50% { transform: translateY(-9px) scale(1.03); }
    100% { transform: translateY(0px) scale(1); }
}
.pancreas-img {
    width: 195px;
    height: 195px;
    object-fit: cover;
    border-radius: 22px;
    animation: floatPancreas 3.5s ease-in-out infinite;
    box-shadow: 0 12px 26px rgba(236, 72, 153, 0.22);
    border: 2px solid #FFFFFF;
}
.pink-hero {
    background: linear-gradient(135deg, #FFFFFF 0%, #FFF0F5 55%, #FCE7F3 100%);
    border: 1.5px solid #F9A8D4;
    border-radius: 24px;
    padding: 24px 32px;
    box-shadow: 0 12px 30px rgba(236, 72, 153, 0.12);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
}
.pink-badge {
    background: #FCE7F3;
    color: #BE185D;
    display: inline-block;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 10px;
}
.pink-title {
    font-size: 36px;
    font-weight: 800;
    color: #831843;
    margin: 0 0 8px 0;
}
.pink-sub {
    font-size: 15px;
    color: #4B5563;
    margin: 0;
    max-width: 560px;
    line-height: 1.6;
}
.pink-kpi {
    background: #FFFFFF;
    border: 1px solid #FBCFE8;
    border-left: 5px solid #EC4899;
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 6px 18px rgba(236, 72, 153, 0.07);
    margin-bottom: 12px;
}
.pink-kpi-label {
    font-size: 12px;
    color: #9D174D;
    font-weight: 700;
    text-transform: uppercase;
}
.pink-kpi-val {
    font-size: 30px;
    font-weight: 800;
    color: #1F2937;
    margin-top: 2px;
}
.card-title {
    font-size: 16px;
    font-weight: 700;
    color: #831843;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("Debernardi et al 2020 data.csv")

def get_img_html():
    for fname in ["pancreas.jpg", "pancreas.png", "pancreas.jpeg"]:
        if os.path.exists(fname):
            with open(fname, "rb") as f:
                b64 = base64.b64encode(f.read()).decode()
            ext = fname.split(".")[-1]
            return f'<img src="data:image/{ext};base64,{b64}" class="pancreas-img"/>'
    return ""

df = load_data()
counts = df["diagnosis"].value_counts()

with st.sidebar:
    st.title("🩺 PancreaPredict AI")
    st.caption("Smart Pancreatic Biomarker System")
    st.markdown("---")
    st.info("⚠️ **Research Disclaimer:** Educational research prototype only. Not for actual medical diagnosis.")

img_tag = get_img_html()

hero_html = f"""
<div class="pink-hero">
    <div>
        <div class="pink-badge">✨ CLINICAL AI • DEBERNARDI 2020</div>
        <div class="pink-title">PancreaPredict AI</div>
        <p class="pink-sub">
            An interactive machine learning dashboard analyzing urinary biomarkers for non-invasive early detection and risk stratification of pancreatic cancer.
        </p>
    </div>
    <div style="flex-shrink:0;">
        {img_tag}
    </div>
</div>
"""
st.markdown(hero_html, unsafe_allow_html=True)
st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f'<div class="pink-kpi"><div class="pink-kpi-label">Total Patients</div><div class="pink-kpi-val">{len(df)}</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="pink-kpi" style="border-left-color:#10B981;"><div class="pink-kpi-label">Healthy (Control)</div><div class="pink-kpi-val">{counts.get(1, 0)}</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="pink-kpi" style="border-left-color:#F59E0B;"><div class="pink-kpi-label">Benign Disease</div><div class="pink-kpi-val">{counts.get(2, 0)}</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="pink-kpi" style="border-left-color:#E11D48;"><div class="pink-kpi-label">Pancreatic Cancer</div><div class="pink-kpi-val">{counts.get(3, 0)}</div></div>', unsafe_allow_html=True)

mid_left, mid_right = st.columns([1, 1.7])

with mid_left:
    with st.container(border=True):
        st.markdown('<div class="card-title">Cohort Breakdown</div>', unsafe_allow_html=True)
        fig_ring = go.Figure(data=[go.Pie(
            labels=["Healthy", "Benign", "Cancer"],
            values=[counts.get(1, 0), counts.get(2, 0), counts.get(3, 0)],
            hole=0.7,
            marker=dict(colors=["#10B981", "#F59E0B", "#EC4899"]),
            textinfo="none"
        )])
        fig_ring.update_layout(
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5),
            margin=dict(t=10, b=30, l=10, r=10),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            annotations=[dict(text=f"<b>{len(df)}</b><br>Patients", x=0.5, y=0.5, font=dict(size=18, color="#831843"), showarrow=False)]
        )
        st.plotly_chart(fig_ring, use_container_width=True, config={"displayModeBar": False})

with mid_right:
    with st.container(border=True):
        st.markdown('<div class="card-title">Patient Age & Cohort Trend</div>', unsafe_allow_html=True)
        age_df = df.dropna(subset=["age"]).copy()
        age_df["Age Group"] = (age_df["age"] // 10) * 10
        trend = age_df.groupby(["Age Group", "diagnosis"]).size().unstack(fill_value=0)
        fig_trend = go.Figure()
        colors_trend = {1: ("Healthy", "#10B981", "rgba(16, 185, 129, 0.12)"), 2: ("Benign", "#F59E0B", "rgba(245, 158, 11, 0.12)"), 3: ("Cancer", "#EC4899", "rgba(236, 72, 153, 0.16)")}
        for k, (name, line_c, fill_c) in colors_trend.items():
            if k in trend.columns:
                fig_trend.add_trace(go.Scatter(
                    x=trend.index,
                    y=trend[k],
                    name=name,
                    mode="lines+markers",
                    line=dict(color=line_c, width=3, shape="spline"),
                    fill="tozeroy",
                    fillcolor=fill_c
                ))
        fig_trend.update_layout(
            margin=dict(t=10, b=20, l=10, r=10),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="top", y=1.12, xanchor="right", x=1),
            xaxis=dict(showgrid=False, title=None),
            yaxis=dict(showgrid=True, gridcolor="rgba(236, 72, 153, 0.08)", title=None)
        )
        st.plotly_chart(fig_trend, use_container_width=True, config={"displayModeBar": False})