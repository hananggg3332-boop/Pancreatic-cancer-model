import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Data Analysis | PancreaPredict AI",
    page_icon="📊",
    layout="wide"
)
from style import apply_pink_theme
apply_pink_theme()
@st.cache_data
def load_data():
    df = pd.read_csv("Debernardi et al 2020 data.csv")
    label_map = {1: "Healthy (Control)", 2: "Benign Disease", 3: "Pancreatic Cancer"}
    df["Diagnosis Label"] = df["diagnosis"].map(label_map).fillna(df["diagnosis"].astype(str))
    return df

df = load_data()

with st.sidebar:
    st.title("🩺 PancreaPredict AI")
    st.markdown("---")
    st.info("⚠️ **Research Disclaimer:** This application is an educational research prototype and is NOT intended for actual medical diagnosis.")

st.title("📊 Exploratory Data Analysis")
st.write("Interactive visual breakdown of patient demographics and urinary biomarkers.")

color_map = {
    "Healthy (Control)": "#10B981",
    "Benign Disease": "#F59E0B",
    "Pancreatic Cancer": "#EF4444"
}

col1, col2 = st.columns(2)

with col1:
    st.subheader("Diagnosis Distribution")
    fig_dist = px.pie(
        df,
        names="Diagnosis Label",
        hole=0.45,
        color="Diagnosis Label",
        color_discrete_map=color_map
    )
    fig_dist.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(fig_dist, use_container_width=True)

with col2:
    st.subheader("Age Distribution by Diagnosis")
    fig_age = px.histogram(
        df,
        x="age",
        color="Diagnosis Label",
        barmode="overlay",
        nbins=25,
        color_discrete_map=color_map,
        opacity=0.7
    )
    fig_age.update_layout(xaxis_title="Age", yaxis_title="Number of Patients")
    st.plotly_chart(fig_age, use_container_width=True)

biomarkers = [c for c in ["plasma_CA19_9", "creatinine", "LYVE1", "REG1B", "TFF1", "REG1A"] if c in df.columns]
if not biomarkers:
    biomarkers = [c for c in df.select_dtypes(include="number").columns if c not in ["diagnosis", "age"]]

st.subheader("Average Biomarkers Comparison")
avg_df = df.groupby("Diagnosis Label")[biomarkers].mean().reset_index()
avg_melted = avg_df.melt(id_vars="Diagnosis Label", var_name="Biomarker", value_name="Average Level")
fig_bio = px.bar(
    avg_melted,
    x="Biomarker",
    y="Average Level",
    color="Diagnosis Label",
    barmode="group",
    color_discrete_map=color_map,
    log_y=True
)
st.plotly_chart(fig_bio, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.subheader("Correlation Heatmap")
    numeric_cols = [c for c in ["age"] + biomarkers if c in df.columns]
    corr = df[numeric_cols].corr()
    fig_heat = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )
    st.plotly_chart(fig_heat, use_container_width=True)

with col4:
    st.subheader("Biomarker Box Plot")
    selected_bio = st.selectbox("Select a Biomarker:", biomarkers)
    fig_box = px.box(
        df,
        x="Diagnosis Label",
        y=selected_bio,
        color="Diagnosis Label",
        color_discrete_map=color_map
    )
    fig_box.update_layout(showlegend=False)
    st.plotly_chart(fig_box, use_container_width=True)