import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Model Performance | PancreaPredict AI",
    page_icon="🏆",
    layout="wide"
)
from style import apply_pink_theme
apply_pink_theme()
with st.sidebar:
    st.title("🩺 PancreaPredict AI")
    st.markdown("---")
    st.info("⚠️ **Research Disclaimer:** This application is an educational research prototype and is NOT intended for actual medical diagnosis.")

st.title("🏆 Model Performance Comparison")
st.write("Evaluation of 5 machine learning algorithms across Accuracy, Precision, Recall, and F1-Score.")

models_data = pd.DataFrame({
    "Model": ["Random Forest", "Logistic Regression", "SVM", "KNN", "Decision Tree"],
    "Accuracy": [0.754, 0.678, 0.678, 0.636, 0.602],
    "Precision": [0.749, 0.688, 0.694, 0.643, 0.599],
    "Recall": [0.754, 0.684, 0.685, 0.640, 0.605],
    "F1-Score": [0.750, 0.664, 0.661, 0.632, 0.597]
})

best_row = models_data.loc[models_data["F1-Score"].idxmax()]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Best Model", best_row["Model"])
col2.metric("Accuracy", f"{best_row['Accuracy']*100:.1f}%")
col3.metric("Precision", f"{best_row['Precision']*100:.1f}%")
col4.metric("F1-Score", f"{best_row['F1-Score']*100:.1f}%")

st.subheader("Models Comparison Chart")
melted = models_data.melt(id_vars="Model", var_name="Metric", value_name="Score")
fig_bar = px.bar(
    melted,
    x="Model",
    y="Score",
    color="Metric",
    barmode="group",
    range_y=[0, 1.05],
    text_auto=".3f"
)
st.plotly_chart(fig_bar, use_container_width=True)

col_left, col_right = st.columns([1, 1])

with col_left:
    st.subheader("Detailed Metrics Table")
    st.dataframe(models_data, use_container_width=True, hide_index=True)

with col_right:
    st.subheader("Confusion Matrix")
    cm_dict = {
        "Random Forest": [[28, 6, 3], [10, 26, 5], [0, 3, 37]],
        "Logistic Regression": [[30, 6, 1], [19, 16, 6], [4, 2, 34]],
        "SVM": [[32, 3, 2], [14, 19, 8], [4, 3, 33]],
        "KNN": [[27, 7, 3], [15, 19, 7], [5, 5, 30]],
        "Decision Tree": [[24, 11, 2], [18, 16, 7], [4, 5, 31]]
    }
    selected_model = st.selectbox("Select Model:", list(cm_dict.keys()))
    labels = ["Healthy", "Benign", "Cancer"]
    fig_cm = px.imshow(
        cm_dict[selected_model],
        x=labels,
        y=labels,
        text_auto=True,
        color_continuous_scale="Blues",
        labels=dict(x="Predicted Label", y="Actual Label", color="Count")
    )
    st.plotly_chart(fig_cm, use_container_width=True)