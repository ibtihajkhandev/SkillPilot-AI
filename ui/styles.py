# Custom CSS styles for premium UI look

import streamlit as st

def apply_styles():
    st.markdown("""
        <style>
        /* Main background and text */
        .main {
            background: linear-gradient(135deg, #0e1117 0%, #161b22 100%);
            color: #c9d1d9;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Premium Card style */
        .card {
            background-color: #0d1117;
            border: 1px solid #30363d;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        
        /* Gradient header text */
        .gradient-text {
            background: linear-gradient(90deg, #58a6ff 0%, #bc8cff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
        }
        
        /* Input highlights */
        .stTextInput > div > div > input, .stTextArea > div > div > textarea {
            background-color: #1f242c !important;
            border: 1px solid #30363d !important;
            color: #f0f6fc !important;
            border-radius: 8px !important;
        }
        .stTextInput > div > div > input:focus, .stTextArea > div > div > textarea:focus {
            border-color: #58a6ff !important;
            box-shadow: 0 0 0 2px rgba(88, 166, 255, 0.3) !important;
        }
        </style>
    """, unsafe_allow_html=True)
