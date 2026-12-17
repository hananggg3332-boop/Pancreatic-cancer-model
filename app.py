"""PancreaPredict AI. Run:  streamlit run app.py"""
import streamlit as st

from common import AR_FONT
from lang import setup, t

st.set_page_config(page_title="PancreaPredict AI", page_icon="🎗️", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap');
html, body, .stApp, h1, h2, h3, p, label, input, button { font-family: 'Figtree', sans-serif !important; }
h1 { font-weight: 800 !important; letter-spacing: -.025em; color: #7A1248; }
h2, h3 { letter-spacing: -.01em; color: #7A1248; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1180px; padding-top: 4.2rem; }
.result { border-radius: 14px; padding: 22px 26px; color: #fff; }
.result.high { background: #A3154F; } .result.low { background: #1F6B5C; }
.result b { display: block; font-size: clamp(1.5rem, 3vw, 2.2rem); line-height: 1.2; letter-spacing: -.02em; }
.result p { margin: 8px 0 0; font-size: 1.02rem; }
.scale { position: relative; height: 62px; margin: 30px 4px 4px; }
.scale .bar { position: absolute; top: 14px; left: 0; right: 0; height: 16px; border-radius: 8px; }
.scale .level { position: absolute; top: 6px; height: 32px; border-left: 3px solid #33202A; }
.scale .level span { position: absolute; top: 34px; left: 0; transform: translateX(-50%); white-space: nowrap; font-size: .86rem; color: #6B5160; }
.scale .you { position: absolute; top: 5px; width: 34px; height: 34px; margin-left: -17px; border-radius: 50%; background: #fff; border: 8px solid #33202A; }
</style>""", unsafe_allow_html=True)
setup(AR_FONT, ".scale { direction: ltr; } h1 { line-height: 1.4 !important; }", keep=("in_", "marker"))

page = st.navigation([
    st.Page("views/check.py", title=t("Check a sample", "فحص عينة"), default=True),
    st.Page("views/performance.py", title=t("How good is it", "دقة النموذج")),
    st.Page("views/patients.py", title=t("The patients", "المرضى")),
    st.Page("views/about.py", title=t("About the project", "عن المشروع")),
], position="top")
page.run()
st.divider()
st.caption(t("Student research prototype. It is not a medical device. Never use it to diagnose anyone or to delay seeing a doctor.", "نموذج بحثي لطلاب، وليس جهازًا طبيًا. لا تستخدمه لتشخيص أي شخص أو لتأجيل زيارة الطبيب."))
