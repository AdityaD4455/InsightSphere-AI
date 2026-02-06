"""
Enhanced Styling Module
Professional CSS with glassmorphism and responsive design
"""
import streamlit as st


def apply_styles():
    """Apply comprehensive custom styling to the application"""
    st.markdown("""
    <style>
    /* Import Futuristic Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600&display=swap');

    /* ===== GLOBAL STYLES ===== */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    .stApp {
        background: linear-gradient(135deg, #050505 0%, #0a0a1a 50%, #050510 100%);
        color: #FFFFFF;
        font-family: 'Rajdhani', sans-serif;
    }

    /* ===== CONTAINER LAYOUT ===== */
    .block-container {
        padding-top: 3rem !important;
        padding-bottom: 2rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
    }

    /* ===== REMOVE DEFAULT STREAMLIT ELEMENTS ===== */
    header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}

    /* ===== METRIC CARDS (Glassmorphism) ===== */
    .metric-card {
        background: linear-gradient(135deg, rgba(15, 15, 35, 0.9), rgba(25, 25, 45, 0.8));
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 15px;
        padding: 20px;
        height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.1);
        position: relative;
        overflow: hidden;
    }

    .metric-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(
            45deg,
            transparent,
            rgba(0, 212, 255, 0.05),
            transparent
        );
        transform: rotate(45deg);
        transition: all 0.5s ease;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 212, 255, 0.6);
        box-shadow: 0 12px 40px rgba(0, 212, 255, 0.2);
    }

    .metric-card:hover::before {
        left: 100%;
    }

    .metric-label {
        color: #888;
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 600;
        margin-bottom: 8px;
    }

    .metric-value {
        font-family: 'Orbitron', sans-serif;
        color: #00D4FF;
        font-size: 28px;
        font-weight: 900;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        letter-spacing: 1px;
    }

    /* ===== CHART CONTAINERS ===== */
    .chart-container {
        background: linear-gradient(135deg, rgba(20, 20, 40, 0.6), rgba(30, 30, 50, 0.5));
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 18px;
        padding: 20px;
        margin-top: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }

    .chart-container:hover {
        border-color: rgba(0, 212, 255, 0.3);
        box-shadow: 0 12px 40px rgba(0, 212, 255, 0.15);
    }

    /* ===== SIDEBAR STYLING ===== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 10, 20, 0.95), rgba(15, 15, 30, 0.95));
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(0, 212, 255, 0.2);
    }

    [data-testid="stSidebar"] .stRadio > label {
        color: #00D4FF !important;
        font-weight: 600;
        font-size: 13px;
        letter-spacing: 1px;
    }

    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stMultiSelect label,
    [data-testid="stSidebar"] .stSlider label {
        color: #FFFFFF !important;
        font-weight: 500;
    }

    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, #00D4FF, #0099CC);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
        font-family: 'Orbitron', sans-serif;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #00E5FF, #00B8E6);
        box-shadow: 0 6px 25px rgba(0, 212, 255, 0.5);
        transform: translateY(-2px);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    /* ===== DOWNLOAD BUTTONS ===== */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #8B00FF, #6600CC);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
        font-family: 'Orbitron', sans-serif;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(139, 0, 255, 0.3);
    }

    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, #A020F0, #7B00E6);
        box-shadow: 0 6px 25px rgba(139, 0, 255, 0.5);
        transform: translateY(-2px);
    }

    /* ===== INPUT FIELDS ===== */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select,
    .stMultiSelect > div > div > input {
        background: rgba(20, 20, 40, 0.6) !important;
        border: 1px solid rgba(0, 212, 255, 0.3) !important;
        border-radius: 8px !important;
        color: white !important;
        font-family: 'Rajdhani', sans-serif !important;
    }

    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: rgba(0, 212, 255, 0.6) !important;
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.3) !important;
    }

    /* ===== FILE UPLOADER ===== */
    [data-testid="stFileUploader"] {
        background: rgba(20, 20, 40, 0.4);
        border: 2px dashed rgba(0, 212, 255, 0.4);
        border-radius: 12px;
        padding: 20px;
        transition: all 0.3s ease;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: rgba(0, 212, 255, 0.7);
        background: rgba(20, 20, 40, 0.6);
    }

    /* ===== INFO/SUCCESS/WARNING/ERROR BOXES ===== */
    .stInfo {
        background: rgba(0, 212, 255, 0.1);
        border-left: 4px solid #00D4FF;
        border-radius: 8px;
        padding: 15px;
        color: #E0F7FF;
    }

    .stSuccess {
        background: rgba(0, 255, 144, 0.1);
        border-left: 4px solid #00FF90;
        border-radius: 8px;
        padding: 15px;
        color: #E0FFE8;
    }

    .stWarning {
        background: rgba(255, 193, 7, 0.1);
        border-left: 4px solid #FFC107;
        border-radius: 8px;
        padding: 15px;
        color: #FFF8E1;
    }

    .stError {
        background: rgba(255, 82, 82, 0.1);
        border-left: 4px solid #FF5252;
        border-radius: 8px;
        padding: 15px;
        color: #FFE0E0;
    }

    /* ===== EXPANDER ===== */
    .streamlit-expanderHeader {
        background: rgba(20, 20, 40, 0.6);
        border: 1px solid rgba(0, 212, 255, 0.2);
        border-radius: 10px;
        color: #00D4FF !important;
        font-weight: 600;
    }

    .streamlit-expanderHeader:hover {
        border-color: rgba(0, 212, 255, 0.5);
    }

    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(20, 20, 40, 0.4);
        border-radius: 10px;
        padding: 5px;
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: #888;
        font-weight: 600;
        padding: 10px 20px;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.2), rgba(0, 212, 255, 0.1));
        color: #00D4FF !important;
        border: 1px solid rgba(0, 212, 255, 0.3);
    }

    /* ===== SPINNER ===== */
    .stSpinner > div {
        border-top-color: #00D4FF !important;
    }

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(10, 10, 20, 0.5);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00D4FF, #0099CC);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #00E5FF, #00B8E6);
    }

    /* ===== ANIMATIONS ===== */
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px rgba(0, 212, 255, 0.5); }
        50% { box-shadow: 0 0 20px rgba(0, 212, 255, 0.8); }
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .chart-container {
        animation: fadeIn 0.5s ease-out;
    }

    /* ===== RESPONSIVE DESIGN ===== */
    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        .metric-card {
            height: auto;
            min-height: 100px;
        }

        .metric-value {
            font-size: 22px;
        }
    }

    /* ===== PLOTLY CHART STYLING ===== */
    .js-plotly-plot .plotly .modebar {
        background: rgba(20, 20, 40, 0.8) !important;
        border-radius: 8px;
    }

    .js-plotly-plot .plotly .modebar-btn {
        color: #00D4FF !important;
    }

    /* ===== SELECT BOX DROPDOWN ===== */
    [data-baseweb="select"] > div {
        background: rgba(20, 20, 40, 0.8) !important;
        border-color: rgba(0, 212, 255, 0.3) !important;
    }

    [data-baseweb="popover"] {
        background: rgba(20, 20, 40, 0.95) !important;
        backdrop-filter: blur(10px);
    }

    /* ===== MULTISELECT ===== */
    [data-baseweb="tag"] {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.3), rgba(0, 212, 255, 0.2)) !important;
        border: 1px solid rgba(0, 212, 255, 0.4) !important;
        color: #00E5FF !important;
    }

    /* ===== SLIDER ===== */
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #00D4FF, #0099CC) !important;
    }

    .stSlider > div > div > div > div {
        background: #00E5FF !important;
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.6);
    }

    /* ===== CODE BLOCKS ===== */
    code {
        background: rgba(20, 20, 40, 0.8) !important;
        color: #00FF90 !important;
        border: 1px solid rgba(0, 212, 255, 0.2) !important;
        border-radius: 5px;
        padding: 2px 6px;
        font-family: 'Courier New', monospace;
    }

    pre {
        background: rgba(20, 20, 40, 0.8) !important;
        border: 1px solid rgba(0, 212, 255, 0.2) !important;
        border-radius: 8px;
        padding: 15px;
    }

    /* ===== DATAFRAME STYLING ===== */
    .dataframe {
        background: rgba(20, 20, 40, 0.6) !important;
        color: white !important;
    }

    .dataframe th {
        background: rgba(0, 212, 255, 0.2) !important;
        color: #00D4FF !important;
        font-weight: 600 !important;
    }

    .dataframe td {
        border-color: rgba(255, 255, 255, 0.1) !important;
    }

    /* ===== PROGRESS BAR ===== */
    .stProgress > div > div {
        background: linear-gradient(90deg, #00D4FF, #8B00FF) !important;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)
