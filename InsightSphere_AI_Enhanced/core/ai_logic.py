"""
AI Logic Engine - Enhanced Version with Real AI Integration
Supports both local ML and Claude API for intelligent insights
"""
import pandas as pd
import numpy as np
import datetime
import os
from typing import List, Dict, Any
import streamlit as st


class SpaceAI:
    """
    Advanced AI engine for predictive analytics and natural language interactions
    Supports both local ML algorithms and Claude API integration
    """
    
    def __init__(self):
        self.use_real_ai = os.getenv('ANTHROPIC_API_KEY') is not None
        self.model = "claude-sonnet-4-20250514"
        self.conversation_history = []
    
    @st.cache_data(ttl=300)
    def get_predictive_forecast(_self, df: pd.DataFrame, days: int = 30) -> pd.DataFrame:
        """
        Generate ML-powered forecast using time series analysis
        
        Args:
            df: Historical data
            days: Number of days to forecast
            
        Returns:
            DataFrame with historical and predicted values
        """
        if df.empty:
            return pd.DataFrame()
        
        try:
            # Aggregate data by date
            history = df.groupby('Date')['Reach'].sum().sort_index()
            
            if len(history) < 2:
                return pd.DataFrame()
            
            last_date = history.index[-1]
            last_val = history.iloc[-1]
            
            # Calculate trend using linear regression on recent data
            recent_window = min(14, len(history))
            recent_data = history.tail(recent_window)
            
            # Simple linear trend calculation
            x = np.arange(len(recent_data))
            y = recent_data.values
            
            # Calculate slope (trend)
            if len(x) > 1:
                slope = np.polyfit(x, y, 1)[0]
                daily_growth_rate = 1 + (slope / last_val)
            else:
                daily_growth_rate = 1.006  # Default 0.6% daily growth
            
            # Ensure reasonable growth rate
            daily_growth_rate = np.clip(daily_growth_rate, 0.95, 1.15)
            
            # Generate future dates
            future_dates = [
                last_date + datetime.timedelta(days=x) 
                for x in range(1, days + 1)
            ]
            
            # Generate predictions with trend + seasonality + noise
            predictions = []
            current_val = last_val
            
            for i in range(days):
                # Trend component
                current_val = current_val * daily_growth_rate
                
                # Seasonality component (weekly pattern)
                day_of_week = future_dates[i].dayofweek
                seasonality = 1.0 + (0.05 * np.sin(2 * np.pi * day_of_week / 7))
                
                # Noise component (realistic variance)
                noise = np.random.uniform(0.97, 1.03)
                
                # Combine components
                predicted_value = current_val * seasonality * noise
                predictions.append(predicted_value)
            
            # Create forecast dataframe
            forecast_df = pd.DataFrame({
                'Date': future_dates,
                'Reach': predictions,
                'Status': ['Predicted'] * days
            })
            
            # Create historical dataframe
            history_df = history.reset_index()
            history_df['Status'] = 'Historical'
            
            # Combine
            combined = pd.concat([history_df, forecast_df], ignore_index=True)
            
            return combined
            
        except Exception as e:
            st.warning(f"Forecast generation warning: {str(e)}")
            return pd.DataFrame()
    
    def chat_response(self, query: str, df: pd.DataFrame) -> str:
        """
        Generate intelligent responses to user queries
        Uses Claude API if available, otherwise uses local logic
        
        Args:
            query: User's question
            df: Current dataset
            
        Returns:
            AI-generated response
        """
        if not query or df.empty:
            return "Intelligence Hub: Awaiting tactical input..."
        
        query_lower = query.lower()
        
        # Try Claude API first if available
        if self.use_real_ai:
            try:
                return self._get_claude_response(query, df)
            except Exception as e:
                st.warning(f"AI API unavailable, using local intelligence: {str(e)}")
        
        # Local intelligence fallback
        return self._get_local_response(query_lower, df)
    
    def _get_claude_response(self, query: str, df: pd.DataFrame) -> str:
        """Get response from Claude API"""
        # Prepare data summary for context
        data_summary = self._prepare_data_summary(df)
        
        system_prompt = """You are an AI Admiral assisting with social media analytics. 
        Provide brief, tactical insights in a professional military/space theme style. 
        Keep responses under 100 words and be direct."""
        
        user_prompt = f"""Data Summary:
{data_summary}

User Query: {query}

Provide a tactical, data-driven response."""
        
        # Note: This requires ANTHROPIC_API_KEY environment variable
        import anthropic
        
        client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        
        message = client.messages.create(
            model=self.model,
            max_tokens=200,
            system=system_prompt,
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )
        
        return message.content[0].text
    
    def _get_local_response(self, query: str, df: pd.DataFrame) -> str:
        """Local rule-based response system"""
        # Calculate key metrics
        avg_reach = df['Reach'].mean()
        avg_eng = df['Engagement'].mean()
        total_reach = df['Reach'].sum()
        platforms = df['Platform'].unique().tolist()
        
        # Best platform
        best_platform = df.groupby('Platform')['Engagement'].mean().idxmax()
        best_platform_eng = df[df['Platform'] == best_platform]['Engagement'].mean()
        
        # Response logic
        if "predict" in query or "future" in query or "forecast" in query:
            forecast = self.get_predictive_forecast(df)
            if not forecast.empty:
                future_data = forecast[forecast['Status'] == 'Predicted']
                future_avg = future_data['Reach'].mean()
                current_avg = df['Reach'].mean()
                growth = ((future_avg - current_avg) / current_avg * 100)
                
                return (f"Quantum Forecast Analysis: Based on time-series modeling, "
                       f"reach is projected to {'increase' if growth > 0 else 'decrease'} "
                       f"by {abs(growth):.1f}% over the next 30 days. "
                       f"Expected average: {future_avg:.0f} units.")
            else:
                return "Insufficient historical data for accurate forecasting. Minimum 2 data points required."
        
        elif "compare" in query or "versus" in query or " vs " in query:
            found_platforms = [p for p in platforms if p.lower() in query]
            if len(found_platforms) >= 2:
                p1, p2 = found_platforms[0], found_platforms[1]
                p1_data = df[df['Platform'] == p1]
                p2_data = df[df['Platform'] == p2]
                
                p1_reach = p1_data['Reach'].mean()
                p2_reach = p2_data['Reach'].mean()
                p1_eng = p1_data['Engagement'].mean()
                p2_eng = p2_data['Engagement'].mean()
                
                diff_reach = abs(p1_reach - p2_reach)
                diff_eng = abs(p1_eng - p2_eng)
                
                leader_reach = p1 if p1_reach > p2_reach else p2
                leader_eng = p1 if p1_eng > p2_eng else p2
                
                return (f"Tactical Comparison: {p1} vs {p2}. "
                       f"Reach Leader: {leader_reach} (+{diff_reach:.0f} units). "
                       f"Engagement Leader: {leader_eng} (+{diff_eng:.1f}%). "
                       f"Recommendation: Focus on {leader_eng} for better ROI.")
            return "Please specify two valid platforms to compare (e.g., 'compare Instagram vs LinkedIn')."
        
        elif "reach" in query or "audience" in query:
            return (f"Current Neural Reach: {avg_reach:.0f} units average, "
                   f"{total_reach:,} total. Best performer: {best_platform} "
                   f"with {df[df['Platform'] == best_platform]['Reach'].mean():.0f} avg reach.")
        
        elif "engagement" in query or "velocity" in query:
            return (f"Engagement Velocity: {avg_eng:.2f}% average. "
                   f"Peak: {df['Engagement'].max():.2f}%. "
                   f"{best_platform} leads with {best_platform_eng:.2f}% engagement. "
                   f"Audience resonance within optimal parameters.")
        
        elif "best" in query or "top" in query or "highest" in query:
            top_post = df.nlargest(1, 'PerformanceScore').iloc[0] if 'PerformanceScore' in df.columns else df.nlargest(1, 'Reach').iloc[0]
            return (f"Top Performer: {best_platform} sector dominates with "
                   f"{best_platform_eng:.2f}% engagement. "
                   f"Peak reach: {df['Reach'].max():,} units. "
                   f"Deploy primary assets here for maximum tactical advantage.")
        
        elif "growth" in query:
            if len(df) > 1:
                df_sorted = df.sort_values('Date')
                early = df_sorted.head(int(len(df) * 0.3))
                late = df_sorted.tail(int(len(df) * 0.3))
                
                if not early.empty and not late.empty:
                    growth = ((late['Reach'].mean() - early['Reach'].mean()) / 
                             early['Reach'].mean() * 100)
                    return (f"Growth Analysis: {growth:+.1f}% trajectory detected. "
                           f"{'Positive momentum' if growth > 0 else 'Declining trend'} observed. "
                           f"{'Maintain current strategy' if growth > 0 else 'Recommend tactical adjustment'}.")
            return "Insufficient temporal data for growth analysis."
        
        else:
            return (f"Intelligence Uplink Active. Key Metrics: "
                   f"Avg Reach: {avg_reach:.0f}, Engagement: {avg_eng:.2f}%. "
                   f"Dominant Sector: {best_platform}. "
                   f"System Status: Optimal. Awaiting further commands.")
    
    def _prepare_data_summary(self, df: pd.DataFrame) -> str:
        """Prepare concise data summary for AI context"""
        summary = f"""
        Total Records: {len(df)}
        Date Range: {df['Date'].min()} to {df['Date'].max()}
        Platforms: {', '.join(df['Platform'].unique())}
        Avg Reach: {df['Reach'].mean():.0f}
        Avg Engagement: {df['Engagement'].mean():.2f}%
        Best Platform: {df.groupby('Platform')['Engagement'].mean().idxmax()}
        """
        return summary.strip()
    
    def analyze(self, df: pd.DataFrame) -> List[str]:
        """
        Generate tactical intelligence insights
        
        Args:
            df: Current dataset
            
        Returns:
            List of insight messages
        """
        if df.empty:
            return ["⚠️ No data uplink detected. Awaiting intelligence stream..."]
        
        insights = []
        
        try:
            # Top performer
            best_p = df.groupby('Platform')['Engagement'].mean().idxmax()
            best_eng = df[df['Platform'] == best_p]['Engagement'].mean()
            insights.append(
                f"🚀 DOMINANT SECTOR: {best_p} leading with {best_eng:.2f}% engagement velocity"
            )
            
            # ML Projection
            forecast = self.get_predictive_forecast(df, days=30)
            if not forecast.empty:
                predicted = forecast[forecast['Status'] == 'Predicted']
                historical = forecast[forecast['Status'] == 'Historical']
                
                if not predicted.empty and not historical.empty:
                    growth = ((predicted['Reach'].mean() - historical['Reach'].mean()) / 
                             historical['Reach'].mean() * 100)
                    insights.append(
                        f"📈 ML PROJECTION: {growth:+.1f}% growth trajectory predicted for next cycle"
                    )
            
            # Signal Strength
            peak_reach = df['Reach'].max()
            peak_date = df.loc[df['Reach'].idxmax(), 'Date']
            insights.append(
                f"📡 PEAK SIGNAL: {peak_reach:,} units detected on {peak_date.strftime('%Y-%m-%d')}"
            )
            
            # Tactical Recommendation
            platform_perf = df.groupby('Platform').agg({
                'Reach': 'mean',
                'Engagement': 'mean'
            })
            platform_perf['Score'] = (
                platform_perf['Engagement'] * 0.6 + 
                (platform_perf['Reach'] / platform_perf['Reach'].max() * 100) * 0.4
            )
            top_roi = platform_perf['Score'].idxmax()
            
            insights.append(
                f"🛠️ TACTICAL DIRECTIVE: Deploy 60% resources to {top_roi} for maximum ROI"
            )
            
            # Engagement Health Check
            avg_eng = df['Engagement'].mean()
            if avg_eng < 2.0:
                insights.append("⚠️ ALERT: Low engagement detected. Recommend content optimization protocol")
            elif avg_eng > 5.0:
                insights.append("✅ OPTIMAL: Engagement metrics exceed tactical thresholds")
            
            # Consistency Check
            eng_std = df['Engagement'].std()
            if eng_std > 2.0:
                insights.append("📊 VARIANCE: High engagement volatility. Consider content standardization")
            else:
                insights.append("🎯 STABLE: Consistent engagement patterns across all sectors")
            
        except Exception as e:
            insights.append(f"⚠️ Analysis Warning: {str(e)}")
        
        return insights[:6]  # Return top 6 insights
