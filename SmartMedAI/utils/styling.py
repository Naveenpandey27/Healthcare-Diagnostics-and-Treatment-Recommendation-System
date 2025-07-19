import streamlit as st

def setup_page_style():
    st.markdown("""
    <style>
        .reportview-container {
            background-color: #f0f2f6;
        }
        .big-font {
            font-size: 20px !important;
        }
        .stButton>button {
            background-color: #021526;
            color: white;
            font-size: 18px;
            padding: 10px 24px;
            border-radius: 5px;
        }
        .stTextInput>div>div>input, .stTextArea>div>div>textarea {
            font-size: 16px;
        }
    </style>
    """, unsafe_allow_html=True)