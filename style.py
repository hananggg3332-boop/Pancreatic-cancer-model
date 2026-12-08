import streamlit as st

def apply_pink_theme():
    st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #FFF5F7 0%, #FFE8F0 50%, #FFFFFF 100%);
            color: #1F2937;
        }
        section[data-testid="stSidebar"] {
            background-color: rgba(255, 255, 255, 0.88);
            backdrop-filter: blur(12px);
            border-right: 1px solid #FBCFE8;
        }
        [data-testid="stSidebarNav"] a span {
            color: #4B5563 !important;
            font-weight: 500;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background-color: #FCE7F3 !important;
            border-radius: 12px;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] span {
            color: #DB2777 !important;
            font-weight: 700;
        }
        [data-testid="stAlert"] {
            background-color: #FFF1F2 !important;
            color: #881337 !important;
            border: 1px solid #FECDD3 !important;
            border-radius: 14px !important;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF;
            border: 1px solid #FBCFE8 !important;
            border-radius: 20px !important;
            padding: 16px !important;
            box-shadow: 0 8px 24px rgba(236, 72, 153, 0.07);
        }
    </style>
    """, unsafe_allow_html=True)