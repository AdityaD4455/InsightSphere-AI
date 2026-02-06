"""
InsightSphere AI - Admiral Console
Production-Ready Enhanced Version with Real AI Integration
"""
import streamlit as st
import pandas as pd
import numpy as np
import datetime
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from components.styles import apply_styles
from components.charts import create_space_charts
from components.report_engine import generate_full_pdf_wrapper
from core.data_manager import DataManager
from core.ai_logic import SpaceAI
from core.api_handler import APIHandler
from core.auth import check_authentication

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="InsightSphere AI - Admiral Console",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/insightsphere-ai',
        'Report a bug': 'https://github.com/yourusername/insightsphere-ai/issues',
        'About': '# InsightSphere AI v2.0\nNext-Gen Predictive Intelligence Console'
    }
)

# --- 2. AUTHENTICATION (Optional Feature) ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = True  # Set to False to enable auth

if not st.session_state.authenticated:
    if not check_authentication():
        st.stop()

# --- 3. INITIALIZE SESSION STATE ---
if 'data_cache' not in st.session_state:
    st.session_state.data_cache = {}
if 'api_df' not in st.session_state:
    st.session_state.api_df = None
if 'upload_history' not in st.session_state:
    st.session_state.upload_history = []

# --- 4. INITIALIZE COMPONENTS WITH ERROR HANDLING ---
try:
    apply_styles()
    dm = DataManager()
    ai = SpaceAI()
    api_handler = APIHandler()
except Exception as e:
    st.error(f"⚠️ System Initialization Error: {str(e)}")
    st.stop()

# --- 5. SIDEBAR: MISSION CONTROL ---
st.sidebar.markdown(
    '<h1 style="color:#00D4FF; font-family:Orbitron; font-size:22px;">🛰️ MISSION CONTROL</h1>',
    unsafe_allow_html=True
)
st.sidebar.write("---")

# Source Selection
source_mode = st.sidebar.radio(
    "📡 SELECT UPLINK SOURCE",
    ["Manual CSV Uplink", "Live API Stream", "Demo Mode"],
    key="source_toggle",
    help="Choose your data source: Upload CSV, connect live API, or try demo data"
)
st.sidebar.write("---")

df_filtered = None
df = None

# --- 6. DATA SOURCE LOGIC ---
try:
    if source_mode == "Manual CSV Uplink":
        st.sidebar.subheader("📤 Data Upload")
        uploaded_file = st.sidebar.file_uploader(
            "🔥 Intelligence Data Uplink",
            type=["csv"],
            key="csv_uploader",
            help="Upload your social media analytics CSV file"
        )
        
        if uploaded_file:
            # Cache the uploaded data
            file_hash = hash(uploaded_file.getvalue())
            
            if file_hash in st.session_state.data_cache:
                df = st.session_state.data_cache[file_hash]
                st.sidebar.success("✅ Data loaded from cache!")
            else:
                with st.spinner("🔄 Processing data packets..."):
                    df = dm.process_upload(uploaded_file)
                    st.session_state.data_cache[file_hash] = df
                    st.session_state.upload_history.append({
                        'name': uploaded_file.name,
                        'timestamp': datetime.datetime.now(),
                        'rows': len(df)
                    })
                    st.sidebar.success(f"✅ Loaded {len(df):,} data points!")
    
    elif source_mode == "Live API Stream":
        st.sidebar.subheader("🔗 API Live Link")
        
        col1, col2 = st.sidebar.columns(2)
        with col1:
            api_key = st.text_input(
                "API Key",
                type="password",
                placeholder="sphere_ai_ix_44...",
                help="Your secure API authentication key"
            )
        with col2:
            target_api = st.selectbox(
                "Platform",
                ["Instagram Business", "LinkedIn Marketing", "X (Twitter) v2", "Facebook Graph"],
                help="Select the social media platform"
            )
        
        data_volume = st.sidebar.slider(
            "📊 Data Points (Monthly)",
            1000, 50000, 5000,
            help="Number of data points to fetch"
        )
        
        # Cost Calculator
        costs = {
            "Instagram Business": 0,
            "LinkedIn Marketing": 0.05,
            "X (Twitter) v2": 0.10,
            "Facebook Graph": 0.03
        }
        estimated_cost = data_volume * costs.get(target_api, 0)
        st.sidebar.info(f"💰 Estimated Cost: ${estimated_cost:.2f}/mo")
        
        if st.sidebar.button("⚡ Establish Live Link", type="primary"):
            if api_key and len(api_key) > 10:
                with st.spinner("🌐 Connecting to API endpoint..."):
                    try:
                        df_mock = api_handler.fetch_live_data(
                            platform=target_api,
                            data_points=min(data_volume, 1000)  # Limit for demo
                        )
                        st.session_state.api_df = df_mock
                        st.sidebar.success(f"✅ Connected to {target_api}!")
                    except Exception as e:
                        st.sidebar.error(f"❌ Connection failed: {str(e)}")
            else:
                st.sidebar.error("⚠️ Please enter a valid API key!")
        
        if st.session_state.api_df is not None:
            df = st.session_state.api_df
            
    else:  # Demo Mode
        st.sidebar.subheader("🎮 Demo Mode Active")
        st.sidebar.info("Using sample galactic data for demonstration")
        
        if st.sidebar.button("🚀 Generate Demo Data", type="primary"):
            with st.spinner("🔮 Generating quantum data..."):
                df = api_handler.generate_demo_data()
                st.session_state.api_df = df
                st.sidebar.success("✅ Demo data ready!")
        
        if st.session_state.api_df is not None:
            df = st.session_state.api_df

except Exception as e:
    st.sidebar.error(f"⚠️ Data Source Error: {str(e)}")
    st.error("Failed to load data. Please check your input and try again.")

# --- 7. MAIN APPLICATION LOGIC ---
if df is not None and not df.empty:
    try:
        # Calculate statistics
        stats = dm.get_summary_stats(df)
        
        # Sidebar Filters
        st.sidebar.write("---")
        st.sidebar.write("### 🛠️ Tactical Filters")
        
        platform_list = df['Platform'].unique().tolist()
        selected_platforms = st.sidebar.multiselect(
            "Active Sectors",
            platform_list,
            default=platform_list,
            help="Filter data by platform/sector"
        )
        
        # Date Range Filter
        if 'Date' in df.columns:
            date_range = st.sidebar.date_input(
                "📅 Date Range",
                value=(df['Date'].min(), df['Date'].max()),
                help="Filter by date range"
            )
            if len(date_range) == 2:
                df_filtered = df[
                    (df['Platform'].isin(selected_platforms)) &
                    (df['Date'].dt.date >= date_range[0]) &
                    (df['Date'].dt.date <= date_range[1])
                ]
            else:
                df_filtered = df[df['Platform'].isin(selected_platforms)]
        else:
            df_filtered = df[df['Platform'].isin(selected_platforms)]
        
        # Show filter results
        st.sidebar.caption(f"📊 Filtered: {len(df_filtered):,} / {len(df):,} records")
        
        # Generate charts with caching
        @st.cache_data(ttl=300)  # Cache for 5 minutes
        def get_cached_charts(data_hash):
            return create_space_charts(df_filtered)
        
        data_hash = hash(df_filtered.to_json())
        charts = get_cached_charts(data_hash)
        
        # === HEADER & METRICS ===
        st.markdown(
            '<h2 style="color:white; font-family:Orbitron; margin-bottom:5px;">🚀 INSIGHTSPHERE AI - TACTICAL OVERVIEW</h2>',
            unsafe_allow_html=True
        )
        
        k1, k2, k3, k4 = st.columns(4)
        metrics = [
            ("NEURAL REACH", stats["avg_reach"], ""),
            ("ENGAGEMENT", stats["avg_eng"], ""),
            ("TOP SECTOR", stats["best_platform"], "font-size:1.1rem;"),
            ("SYSTEM", "OPTIMAL", "color:#00FF90;")
        ]
        
        for col, (label, val, style) in zip([k1, k2, k3, k4], metrics):
            with col:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-label">{label}</div>'
                    f'<div class="metric-value" style="{style}">{val}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
        
        # === ML FORECAST SECTION ===
        st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown(
            '<h4 style="font-family:Orbitron; font-size:14px; color:#00D4FF; margin:0;">📈 NEURAL FORECAST (30D)</h4>',
            unsafe_allow_html=True
        )
        
        forecast_data = ai.get_predictive_forecast(df_filtered)
        
        import plotly.express as px
        fig_f = px.line(
            forecast_data,
            x='Date',
            y='Reach',
            color='Status',
            line_dash='Status',
            color_discrete_map={'Historical': '#00D4FF', 'Predicted': '#FF00FF'},
            template="plotly_dark"
        )
        fig_f.update_layout(
            height=280,
            margin=dict(l=10, r=10, t=30, b=10),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_f, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # === VISUALIZATION GRID ===
        st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
        
        # Row 1: Main Charts
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(charts[1], use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(charts[0], use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Row 2: Analysis Grid
        st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
        m1, m2, m3 = st.columns(3)
        for col, idx in zip([m1, m2, m3], [3, 7, 5]):
            with col:
                st.markdown('<div class="chart-container">', unsafe_allow_html=True)
                st.plotly_chart(charts[idx], use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
        
        # Row 3: Deep Analytics
        st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
        m4, m5, m6 = st.columns(3)
        for col, idx in zip([m4, m5, m6], [8, 9, 10]):
            with col:
                st.markdown('<div class="chart-container">', unsafe_allow_html=True)
                st.plotly_chart(charts[idx], use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
        
        # === AI CONSOLE & INSIGHTS ===
        st.markdown('<div style="margin-top: 20px;"></div>', unsafe_allow_html=True)
        col_term, col_insights = st.columns(2)
        
        with col_term:
            st.markdown(
                '<h3 style="font-family:Orbitron; font-size:16px;">🤖 AI Admiral Console</h3>',
                unsafe_allow_html=True
            )
            
            # AI Chat Interface
            query_options = [
                "Select Query...",
                "What's my average reach?",
                "Predict my growth for next month",
                "Which platform performs best?",
                "Compare Instagram vs LinkedIn",
                "What's my engagement velocity?",
                "Analyze my top performing content"
            ]
            
            q = st.selectbox("COMMAND_PROMPT >_", query_options)
            
            if q != "Select Query...":
                with st.spinner("🧠 AI Officer analyzing..."):
                    response = ai.chat_response(q, df_filtered)
                    st.markdown(
                        f'<div style="color:#00FF90; font-family:monospace; background:#000; '
                        f'padding:10px; border-left:3px solid #00FF90; font-size:13px;">'
                        f'[AI_OFFICER]: {response}</div>',
                        unsafe_allow_html=True
                    )
        
        with col_insights:
            st.markdown(
                '<h3 style="font-family:Orbitron; font-size:16px;">📡 Tactical Intelligence</h3>',
                unsafe_allow_html=True
            )
            insights = ai.analyze(df_filtered)
            for msg in insights:
                st.info(f"🛰️ {msg}")
        
        # === EXPORT SECTION ===
        st.markdown('<div style="margin-top: 20px;"></div>', unsafe_allow_html=True)
        
        export_col1, export_col2, export_col3 = st.columns(3)
        
        with export_col1:
            if st.button("📥 Generate Intelligence Export (PDF)", type="primary", use_container_width=True):
                with st.spinner("🔄 Processing Data Segments..."):
                    try:
                        pdf_data = generate_full_pdf_wrapper(df_filtered, stats, charts, ai)
                        st.download_button(
                            label="🛰️ Download Full Tactical Report",
                            data=pdf_data,
                            file_name=f"InsightSphere_Log_{datetime.date.today()}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"PDF Generation Error: {str(e)}")
        
        with export_col2:
            # CSV Export
            csv_data = df_filtered.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📊 Export Data (CSV)",
                data=csv_data,
                file_name=f"InsightSphere_Data_{datetime.date.today()}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with export_col3:
            # JSON Export
            json_data = df_filtered.to_json(orient='records', date_format='iso')
            st.download_button(
                label="🔗 Export Data (JSON)",
                data=json_data,
                file_name=f"InsightSphere_Data_{datetime.date.today()}.json",
                mime="application/json",
                use_container_width=True
            )
        
        # Footer
        st.markdown(
            '<p style="text-align:center; color:#444; font-size:10px; margin-top:20px; '
            'font-family:monospace;">STRICTLY CONFIDENTIAL | GALACTIC ML NETWORK v2.0</p>',
            unsafe_allow_html=True
        )
    
    except Exception as e:
        st.error(f"⚠️ Application Error: {str(e)}")
        with st.expander("🔍 Error Details"):
            st.code(str(e))

else:
    # Landing Page
    st.markdown("<br><br><br><br>", unsafe_allow_html=True)
    st.markdown(
        '<h1 style="text-align:center; font-size:60px; color:#00D4FF; '
        'font-family:Orbitron; letter-spacing:5px;">INSIGHTSPHERE AI</h1>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p style="text-align:center; font-size:20px; color:#888;">'
        'Next-Gen Predictive Intelligence Console</p>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p style="text-align:center; font-size:14px; color:#666; margin-top:30px;">'
        '🛰️ Upload data or connect API to begin tactical analysis</p>',
        unsafe_allow_html=True
    )
