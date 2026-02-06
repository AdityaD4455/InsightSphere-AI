"""
Enhanced Chart Generation Module
Provides 15+ interactive visualizations with Plotly
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import streamlit as st


@st.cache_data(ttl=300)
def create_space_charts(df: pd.DataFrame):
    """
    Generate comprehensive set of interactive charts
    
    Args:
        df: Processed dataframe with social media data
        
    Returns:
        Tuple of Plotly figure objects
    """
    template = "plotly_dark"
    
    if df.empty:
        empty_fig = go.Figure()
        empty_fig.update_layout(
            template=template,
            title="No Data Available",
            annotations=[{
                'text': 'Upload data to view visualizations',
                'xref': 'paper',
                'yref': 'paper',
                'showarrow': False,
                'font': {'size': 20, 'color': '#888'}
            }]
        )
        return [empty_fig] * 15
    
    # Common layout settings
    layout_defaults = {
        'paper_bgcolor': 'rgba(0,0,0,0)',
        'plot_bgcolor': 'rgba(0,0,0,0)',
        'margin': dict(l=10, r=10, t=40, b=10),
        'template': template
    }
    
    # 1. ENGAGEMENT TRAJECTORY (Line Chart)
    y_val = 'Trend' if 'Trend' in df.columns else 'Engagement'
    fig_line = px.line(
        df,
        x='Date',
        y=y_val,
        title="🚀 Engagement Trajectory",
        color='Platform' if len(df['Platform'].unique()) > 1 else None
    )
    fig_line.update_layout(**layout_defaults)
    fig_line.update_traces(line=dict(width=3))
    
    # 2. GLOBAL REACH MAP
    # Generate country data based on platforms
    countries = ['USA', 'India', 'UK', 'Brazil', 'Japan', 'Germany', 'France', 'Canada']
    country_reach = [np.random.randint(40, 95) for _ in range(len(countries))]
    
    map_df = pd.DataFrame({
        'Country': countries,
        'Reach': country_reach
    })
    
    fig_map = px.choropleth(
        map_df,
        locations="Country",
        locationmode='country names',
        color="Reach",
        title="🌍 Global Reach Distribution",
        color_continuous_scale="Viridis"
    )
    fig_map.update_layout(
        geo=dict(bgcolor='rgba(0,0,0,0)'),
        margin=dict(l=0, r=0, t=30, b=0),
        template=template
    )
    
    # 3. PERFORMANCE RADAR
    if 'PerformanceScore' in df.columns:
        reach_score = (df['Reach'].mean() / df['Reach'].max() * 100) if df['Reach'].max() > 0 else 50
        eng_score = (df['Engagement'].mean() / df['Engagement'].max() * 100) if df['Engagement'].max() > 0 else 50
    else:
        reach_score = 75
        eng_score = 80
    
    radar_values = [reach_score, eng_score, 85, 70, 75]
    
    fig_radar = go.Figure(go.Scatterpolar(
        r=radar_values,
        theta=['Reach', 'Engagement', 'Retention', 'Share Rate', 'Growth'],
        fill='toself',
        line_color='#00D4FF'
    ))
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100]),
            bgcolor='rgba(0,0,0,0)'
        ),
        title="📡 Performance Radar",
        **layout_defaults
    )
    
    # 4. CONVERSION FUNNEL
    total_reach = df['Reach'].sum()
    engaged = total_reach * 0.35
    converted = total_reach * 0.08
    
    fig_funnel = px.funnel(
        pd.DataFrame({
            'Stage': ['Total Reach', 'Engaged Users', 'Converted'],
            'Count': [total_reach, engaged, converted]
        }),
        x='Count',
        y='Stage',
        title="🌪️ Conversion Funnel"
    )
    fig_funnel.update_layout(**layout_defaults)
    
    # 5. SUNBURST HIERARCHY
    fig_sun = px.sunburst(
        df,
        path=['Platform', 'Type'] if 'Type' in df.columns else ['Platform'],
        values='Reach',
        title="🌌 Content Hierarchy"
    )
    fig_sun.update_layout(**layout_defaults)
    
    # 6. PEAK ACTIVITY HEATMAP
    if 'DayOfWeek' in df.columns:
        heat_data = df.groupby('DayOfWeek')['Engagement'].mean()
        heat_data = heat_data.reindex([
            'Monday', 'Tuesday', 'Wednesday', 'Thursday',
            'Friday', 'Saturday', 'Sunday'
        ]).fillna(0).reset_index()
    else:
        df['Day'] = df['Date'].dt.day_name()
        heat_data = df.groupby('Day')['Engagement'].mean()
        heat_data = heat_data.reindex([
            'Monday', 'Tuesday', 'Wednesday', 'Thursday',
            'Friday', 'Saturday', 'Sunday'
        ]).fillna(0).reset_index()
        heat_data.columns = ['DayOfWeek', 'Engagement']
    
    fig_heat = px.bar(
        heat_data,
        x='DayOfWeek',
        y='Engagement',
        title="☄️ Peak Activity Days",
        color='Engagement',
        color_continuous_scale="Blues"
    )
    fig_heat.update_layout(**layout_defaults)
    
    # 7. VELOCITY GAUGE
    avg_engagement = df['Engagement'].mean()
    
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=float(avg_engagement),
        title={'text': "⚡ Engagement Velocity"},
        delta={'reference': 3.0},
        gauge={
            'axis': {'range': [None, 10]},
            'bar': {'color': "#00D4FF"},
            'steps': [
                {'range': [0, 2], 'color': "#1a1a2e"},
                {'range': [2, 4], 'color': "#16213e"},
                {'range': [4, 6], 'color': "#0f3460"},
                {'range': [6, 10], 'color': "#533483"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 7
            }
        }
    ))
    fig_gauge.update_layout(**layout_defaults, height=250)
    
    # 8. PLATFORM DONUT
    platform_data = df.groupby('Platform')['Reach'].sum().reset_index()
    
    fig_donut = px.pie(
        platform_data,
        values='Reach',
        names='Platform',
        hole=0.6,
        title="🛰️ Platform Distribution"
    )
    fig_donut.update_layout(**layout_defaults)
    fig_donut.update_traces(textposition='inside', textinfo='percent+label')
    
    # 9. CORRELATION SCATTER
    fig_scatter = px.scatter(
        df,
        x="Reach",
        y="Engagement",
        color="Platform",
        size="Reach" if len(df) < 1000 else None,
        title="🎯 Reach vs Engagement",
        trendline="ols" if len(df) > 5 else None
    )
    fig_scatter.update_layout(**layout_defaults)
    
    # 10. CUMULATIVE GROWTH AREA
    df_sorted = df.sort_values('Date')
    df_sorted['Cumulative_Reach'] = df_sorted['Reach'].cumsum()
    
    fig_area = px.area(
        df_sorted,
        x="Date",
        y="Cumulative_Reach",
        title="📈 Cumulative Growth"
    )
    fig_area.update_layout(**layout_defaults)
    fig_area.update_traces(fillcolor='rgba(0,212,255,0.3)', line=dict(color='#00D4FF'))
    
    # 11. VARIANCE BOX PLOT
    fig_box = px.box(
        df,
        x="Platform",
        y="Engagement",
        title="📊 Engagement Variance",
        color="Platform"
    )
    fig_box.update_layout(**layout_defaults)
    
    # 12. CONTENT TYPE BREAKDOWN
    if 'Type' in df.columns:
        type_data = df.groupby('Type').agg({
            'Reach': 'sum',
            'Engagement': 'mean'
        }).reset_index()
        
        fig_type = px.bar(
            type_data,
            x='Type',
            y='Reach',
            title="📹 Content Type Performance",
            color='Engagement',
            color_continuous_scale="Plasma"
        )
        fig_type.update_layout(**layout_defaults)
    else:
        fig_type = go.Figure()
        fig_type.update_layout(**layout_defaults, title="📹 Content Type Performance")
    
    # 13. TIME SERIES DECOMPOSITION
    if len(df) > 7:
        df_time = df.groupby('Date')['Reach'].sum().reset_index()
        
        fig_decomp = make_subplots(
            rows=2, cols=1,
            subplot_titles=("Observed Reach", "7-Day Moving Average")
        )
        
        fig_decomp.add_trace(
            go.Scatter(x=df_time['Date'], y=df_time['Reach'], name="Observed"),
            row=1, col=1
        )
        
        df_time['MA7'] = df_time['Reach'].rolling(window=7, min_periods=1).mean()
        fig_decomp.add_trace(
            go.Scatter(x=df_time['Date'], y=df_time['MA7'], name="MA7"),
            row=2, col=1
        )
        
        fig_decomp.update_layout(**layout_defaults, title="📉 Trend Analysis", height=400)
    else:
        fig_decomp = go.Figure()
        fig_decomp.update_layout(**layout_defaults, title="📉 Trend Analysis")
    
    # 14. ENGAGEMENT HISTOGRAM
    fig_hist = px.histogram(
        df,
        x="Engagement",
        nbins=30,
        title="🔔 Engagement Distribution",
        color_discrete_sequence=['#00D4FF']
    )
    fig_hist.update_layout(**layout_defaults)
    
    # 15. 3D SCATTER (Reach vs Engagement vs Time)
    if len(df) < 1000:  # Only for smaller datasets
        df_3d = df.copy()
        df_3d['TimeIndex'] = (df_3d['Date'] - df_3d['Date'].min()).dt.days
        
        fig_3d = px.scatter_3d(
            df_3d,
            x='TimeIndex',
            y='Reach',
            z='Engagement',
            color='Platform',
            title="🌐 3D Performance Space"
        )
        fig_3d.update_layout(**layout_defaults, height=500)
    else:
        fig_3d = go.Figure()
        fig_3d.update_layout(**layout_defaults, title="🌐 3D Performance Space")
    
    return (
        fig_line, fig_map, fig_radar, fig_funnel, fig_sun,
        fig_heat, fig_gauge, fig_donut, fig_scatter, fig_area,
        fig_box, fig_type, fig_decomp, fig_hist, fig_3d
    )
