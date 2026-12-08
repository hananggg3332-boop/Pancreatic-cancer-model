import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(
    page_title="Explainability | PancreaPredict AI",
    page_icon="🧠",
    layout="wide"
)
from style import apply_pink_theme
apply_pink_theme()
@st.cache_resource
def load_model():
    return joblib.load("best_model.joblib")

model = load_model()

with st.sidebar:
    st.title("🩺 PancreaPredict AI")
    st.markdown("---")
    st.info("⚠️ **Research Disclaimer:** This application is an educational research prototype and is NOT intended for actual medical diagnosis.")

st.title("🧠 Model Explainability")
st.write("Understanding which clinical features and urinary biomarkers had the strongest influence on the model's predictions.")

classifier = model[-1] if hasattr(model, "__getitem__") else model
importances = classifier.feature_importances_

try:
    feature_names = [name.split("__")[-1] for name in model[:-1].get_feature_names_out()]
except Exception:
    feature_names = list(getattr(model, "feature_names_in_", [f"Feature {i+1}" for i in range(len(importances))]))

if len(feature_names) != len(importances):
    feature_names = [f"Feature {i+1}" for i in range(len(importances))]

imp_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
}).sort_values(by="Importance", ascending=True)

fig_imp = px.bar(
    imp_df,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    color_continuous_scale="Blues",
    text_auto=".3f"
)
fig_imp.update_layout(
    xaxis_title="Relative Importance Score",
    yaxis_title="Biomarker / Clinical Feature",
    coloraxis_showscale=False,
    height=450
)
st.plotly_chart(fig_imp, use_container_width=True)

top_feature = imp_df.iloc[-1]["Feature"]
st.success(f"Most influential factor in the trained model: **{top_feature}**")

st.markdown("### ⚕️ Medical & Research Disclaimer")
st.warning(
    "This dashboard is an **educational and research prototype** built on the Debernardi et al. (2020) dataset. "
    "It is **not** a certified medical device and must **not** be used for clinical diagnosis or treatment decisions. "
    "Always consult qualified healthcare professionals for medical evaluation."
)