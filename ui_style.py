import streamlit as st

def inject_custom_css():
    st.markdown("""
    <style>
    /* Main styling */
    body {
        background-color: #f8f9fa;
        color: black;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Responsive typography */
    @media (max-width: 768px) {
        h1 { font-size: 28px !important; }
        h2 { font-size: 22px !important; }
        h3 { font-size: 18px !important; }
        p { font-size: 14px !important; }
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #4A148C 0%, #7B1FA2 100%);
    }
    
    [data-testid="stSidebar"] .css-1d391kg {
        padding-top: 2rem;
    }
    
    [data-testid="stRadio"] label {
        color: white;
        font-weight: 500;
        padding: 8px;
        border-radius: 5px;
        margin: 5px 0;
        font-size: 14px;
    }
    
    @media (max-width: 768px) {
        [data-testid="stRadio"] label {
            font-size: 12px;
            padding: 6px;
        }
    }
    
    [data-testid="stRadio"] label:hover {
        background-color: rgba(255, 255, 255, 0.1);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #4A148C, #7B1FA2);
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 10px 20px;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    @media (max-width: 768px) {
        .stButton > button {
            padding: 8px 16px;
            font-size: 14px;
        }
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #7B1FA2, #4A148C);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Container responsive padding */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }
    
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem;
        }
    }
    
    /* Info boxes responsive */
    .stInfo {
        margin-bottom: 1rem;
    }
    
    @media (max-width: 768px) {
        .stInfo {
            font-size: 14px;
        }
    }
    
    /* Responsive text elements */
    .stMarkdown {
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    @media (max-width: 768px) {
        .stMarkdown h1 {
            font-size: 24px !important;
        }
        .stMarkdown h2 {
            font-size: 20px !important;
        }
        .stMarkdown h3 {
            font-size: 16px !important;
        }
    }
    
    /* Dataframe responsive */
    .stDataFrame {
        overflow-x: auto;
    }
    
    /* Charts responsive */
    .element-container {
        width: 100%;
    }
    
    @media (max-width: 768px) {
        .element-container iframe {
            width: 100% !important;
            height: 300px !important;
        }
    }
    
    /* Input fields responsive */
    .stTextInput > div > div > input,
    .stSelectbox > div > div {
        font-size: 14px;
    }
    
    @media (max-width: 768px) {
        .stTextInput > div > div > input,
        .stSelectbox > div > div {
            font-size: 16px; /* Prevents zoom on iOS */
        }
    }
    
    /* Columns responsive */
    @media (max-width: 768px) {
        .stColumns > div {
            margin-bottom: 1rem;
        }
    }
    
    /* Header responsive */
    @media (max-width: 768px) {
        h1 {
            font-size: 24px !important;
        }
    }
    
    /* Tables and dataframes */
    .stDataFrame table {
        width: 100% !important;
        table-layout: auto !important;
    }
    
    @media (max-width: 768px) {
        .stDataFrame {
            font-size: 12px;
        }
    }
    
    /* Sidebar responsive */
    @media (max-width: 768px) {
        [data-testid="stSidebar"][aria-expanded="true"] {
            width: 200px;
        }
    }
    
    /* Ensure text doesn't overflow */
    * {
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    /* Mobile-friendly spacing */
    @media (max-width: 768px) {
        .stApp {
            padding: 0.5rem;
        }
        
        .element-container {
            margin-bottom: 1rem;
        }
    }
    
    /* Medicare box responsive */
    .medicare-box {
        background: #2E7D32;
        color: white;
        border-left: 4px solid #4CAF50;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        font-family: 'Segoe UI', sans-serif;
        line-height: 1.6;
        white-space: pre-line;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        word-wrap: break-word;
    }
    
    @media (max-width: 768px) {
        .medicare-box {
            padding: 12px;
            font-size: 14px;
        }
    }
    
    /* Streamlit default responsive fixes */
    .stAlert {
        word-wrap: break-word;
    }
    
    .stSuccess {
        word-wrap: break-word;
    }
    
    .stError {
        word-wrap: break-word;
    }
    
    .stWarning {
        word-wrap: break-word;
    }
    
    /* Hide empty spaces */
    .empty-container {
        display: none;
    }
    </style>
    """, unsafe_allow_html=True)

