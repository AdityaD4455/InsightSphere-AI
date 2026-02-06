"""
Enhanced Report Engine
Professional PDF generation with charts and data tables
"""
from fpdf import FPDF
import os
import datetime
import tempfile
from typing import List, Any
import pandas as pd


class MissionReport(FPDF):
    """
    Professional PDF report generator for InsightSphere AI
    Includes executive summary, visualizations, and data tables
    """
    
    def __init__(self, df: pd.DataFrame, stats: dict, charts: List = None):
        super().__init__()
        self.df = df
        self.stats = stats
        self.charts = charts
        self.temp_files = []
        
        # Initialize first page
        self.add_page()
        self.set_fill_color(10, 10, 25)
        self.rect(0, 0, 210, 297, 'F')
    
    def header(self):
        """Page header with branding"""
        if self.page_no() == 1:
            # Title
            self.set_font('helvetica', 'B', 28)
            self.set_text_color(0, 212, 255)
            self.cell(0, 15, 'INSIGHTSPHERE AI', 0, 1, 'C')
            
            # Subtitle
            self.set_font('helvetica', 'B', 11)
            self.set_text_color(140, 140, 180)
            self.cell(0, 6, 'TACTICAL INTELLIGENCE BRIEFING', 0, 1, 'C')
            
            # Date and classification
            self.set_font('helvetica', 'I', 9)
            self.set_text_color(100, 100, 120)
            self.cell(0, 5, f'Generated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")} UTC', 0, 1, 'C')
            self.ln(8)
        else:
            # Page number for other pages
            self.set_font('helvetica', 'I', 8)
            self.set_text_color(100, 100, 120)
            self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
            self.ln(15)
    
    def footer(self):
        """Page footer"""
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(80, 80, 100)
        self.cell(0, 10, 'STRICTLY CONFIDENTIAL | GALACTIC ML NETWORK', 0, 0, 'C')
    
    def generate_report(self, ai_obj):
        """Generate complete report"""
        try:
            self._section_executive_summary()
            self._section_performance_badges()
            self._section_visual_matrix()
            self._section_data_tables()
            self._section_ai_insights(ai_obj)
            self._section_recommendations()
            self._section_appendix()
        except Exception as e:
            self.add_page()
            self.set_text_color(255, 0, 0)
            self.cell(0, 10, f'Report Generation Error: {str(e)}', 0, 1)
    
    def _section_executive_summary(self):
        """Executive Summary Section"""
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'I. EXECUTIVE SUMMARY', 0, 1)
        self.ln(3)
        
        self.set_font('helvetica', '', 11)
        self.set_text_color(200, 200, 200)
        
        summary_text = (
            f"Intelligence analysis of {len(self.df):,} neural data packets reveals "
            f"Sector {self.stats.get('best_platform', 'N/A')} as the dominant tactical node. "
            f"Average neural reach stands at {self.stats.get('avg_reach', 'N/A')} units with "
            f"engagement velocity of {self.stats.get('avg_eng', 'N/A')}. "
            f"Total reach achieved: {self.stats.get('total_reach', 0):,} units across "
            f"{self.stats.get('total_posts', 0):,} deployments. "
        )
        
        if 'growth_rate' in self.stats:
            summary_text += (
                f"Growth trajectory shows {self.stats['growth_rate']} trend over the analysis period."
            )
        
        self.multi_cell(0, 6, summary_text)
        self.ln(5)
    
    def _section_performance_badges(self):
        """Performance Status Badges"""
        self.set_font('helvetica', 'B', 10)
        
        # System Status
        self.set_fill_color(20, 60, 40)
        self.set_text_color(0, 255, 144)
        self.cell(60, 8, "  SYSTEM: OPERATIONAL", 1, 0, 'L', True)
        self.cell(5, 8, "", 0, 0)
        
        # Security Level
        self.set_fill_color(20, 40, 80)
        self.set_text_color(0, 212, 255)
        self.cell(60, 8, "  SECURITY: LEVEL 5", 1, 0, 'L', True)
        self.cell(5, 8, "", 0, 0)
        
        # Data Integrity
        self.set_fill_color(60, 20, 80)
        self.set_text_color(255, 0, 255)
        self.cell(60, 8, "  INTEGRITY: VERIFIED", 1, 1, 'L', True)
        self.ln(8)
    
    def _section_visual_matrix(self):
        """Visual Analytics Matrix"""
        if not self.charts:
            return
        
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'II. TACTICAL VISUAL MATRIX', 0, 1)
        self.ln(3)
        
        try:
            # Select key charts for report
            chart_indices = [1, 0, 3, 7, 5, 2]  # Map, Line, Funnel, Donut, Heat, Radar
            chart_files = []
            
            # Export charts to temporary files
            for i, chart_idx in enumerate(chart_indices):
                if chart_idx < len(self.charts):
                    temp_file = tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix='.png',
                        dir=tempfile.gettempdir()
                    )
                    temp_path = temp_file.name
                    temp_file.close()
                    
                    try:
                        self.charts[chart_idx].write_image(
                            temp_path,
                            engine="kaleido",
                            width=800,
                            height=450,
                            scale=1.5
                        )
                        chart_files.append(temp_path)
                        self.temp_files.append(temp_path)
                    except Exception as e:
                        print(f"Chart export error: {e}")
            
            # Add charts to PDF in grid layout
            if chart_files:
                for i in range(0, len(chart_files), 2):
                    y_coord = self.get_y()
                    
                    # Left chart
                    if i < len(chart_files):
                        self.image(chart_files[i], 10, y_coord, 92)
                    
                    # Right chart
                    if i + 1 < len(chart_files):
                        self.image(chart_files[i + 1], 108, y_coord, 92)
                    
                    self.ln(50)
                    
                    # Add page if needed
                    if self.get_y() > 240 and i + 2 < len(chart_files):
                        self.add_page()
                        self.set_fill_color(10, 10, 25)
                        self.rect(0, 0, 210, 297, 'F')
        
        except Exception as e:
            self.set_text_color(255, 100, 100)
            self.cell(0, 10, f"Chart rendering error: {str(e)}", 0, 1)
        
        self.ln(5)
    
    def _section_data_tables(self):
        """Data Analytics Tables"""
        self.add_page()
        self.set_fill_color(10, 10, 25)
        self.rect(0, 0, 210, 297, 'F')
        
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'III. DATA ANALYTICS', 0, 1)
        self.ln(3)
        
        # Platform Performance Table
        self._create_platform_table()
        self.ln(8)
        
        # Top Performing Posts
        self._create_top_posts_table()
        self.ln(5)
    
    def _create_platform_table(self):
        """Platform comparison table"""
        self.set_font('helvetica', 'B', 12)
        self.set_text_color(0, 212, 255)
        self.cell(0, 8, 'Platform Performance Summary', 0, 1)
        self.ln(2)
        
        # Table header
        self.set_fill_color(30, 30, 60)
        self.set_text_color(0, 212, 255)
        self.set_font('helvetica', 'B', 9)
        
        self.cell(50, 8, "  PLATFORM", 1, 0, 'L', True)
        self.cell(35, 8, "  AVG REACH", 1, 0, 'L', True)
        self.cell(35, 8, "  AVG ENG%", 1, 0, 'L', True)
        self.cell(35, 8, "  POSTS", 1, 0, 'L', True)
        self.cell(35, 8, "  TOTAL REACH", 1, 1, 'L', True)
        
        # Table data
        platform_stats = self.df.groupby('Platform').agg({
            'Reach': ['mean', 'sum'],
            'Engagement': 'mean',
            'Date': 'count'
        }).round(2)
        
        self.set_font('helvetica', '', 9)
        self.set_text_color(200, 200, 200)
        
        for platform in platform_stats.index[:10]:  # Top 10 platforms
            self.cell(50, 7, f"  {platform}", 1)
            self.cell(35, 7, f"  {int(platform_stats.loc[platform, ('Reach', 'mean')]):,}", 1)
            self.cell(35, 7, f"  {platform_stats.loc[platform, ('Engagement', 'mean')]:.2f}%", 1)
            self.cell(35, 7, f"  {int(platform_stats.loc[platform, ('Date', 'count')]):,}", 1)
            self.cell(35, 7, f"  {int(platform_stats.loc[platform, ('Reach', 'sum')]):,}", 1)
            self.ln()
    
    def _create_top_posts_table(self):
        """Top performing posts table"""
        self.set_font('helvetica', 'B', 12)
        self.set_text_color(0, 212, 255)
        self.cell(0, 8, 'Top 5 Performing Data Points', 0, 1)
        self.ln(2)
        
        # Table header
        self.set_fill_color(30, 30, 60)
        self.set_text_color(0, 212, 255)
        self.set_font('helvetica', 'B', 9)
        
        self.cell(45, 8, "  DATE", 1, 0, 'L', True)
        self.cell(50, 8, "  PLATFORM", 1, 0, 'L', True)
        self.cell(45, 8, "  REACH", 1, 0, 'L', True)
        self.cell(50, 8, "  ENGAGEMENT", 1, 1, 'L', True)
        
        # Table data
        top_posts = self.df.nlargest(5, 'Reach')
        
        self.set_font('helvetica', '', 9)
        self.set_text_color(200, 200, 200)
        
        for _, row in top_posts.iterrows():
            self.cell(45, 7, f"  {row['Date'].strftime('%Y-%m-%d')}", 1)
            self.cell(50, 7, f"  {row['Platform']}", 1)
            self.cell(45, 7, f"  {int(row['Reach']):,}", 1)
            self.cell(50, 7, f"  {row['Engagement']:.2f}%", 1)
            self.ln()
    
    def _section_ai_insights(self, ai_obj):
        """AI-Generated Insights Section"""
        self.ln(10)
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'IV. AI TACTICAL INSIGHTS', 0, 1)
        self.ln(3)
        
        # Get AI insights
        insights = ai_obj.analyze(self.df)
        
        self.set_font('helvetica', '', 10)
        self.set_text_color(200, 200, 200)
        
        for i, insight in enumerate(insights, 1):
            # Clean emoji and special characters
            clean_insight = insight.encode('ascii', 'ignore').decode('ascii')
            self.multi_cell(0, 6, f"{i}. {clean_insight}")
            self.ln(2)
        
        self.ln(5)
        
        # AI Q&A Section
        self.set_font('helvetica', 'B', 12)
        self.set_text_color(0, 212, 255)
        self.cell(0, 8, 'Admiral Console Interrogation', 0, 1)
        self.ln(2)
        
        questions = [
            "What is my predicted growth?",
            "Which platform has the highest ROI?",
            "What are my peak engagement times?"
        ]
        
        for q in questions:
            self.set_font('helvetica', 'B', 9)
            self.set_text_color(0, 212, 255)
            self.multi_cell(0, 5, f"> QUERY: {q}")
            
            ans = ai_obj.chat_response(q, self.df)
            clean_ans = str(ans).encode('ascii', 'ignore').decode('ascii')
            
            self.set_font('helvetica', 'I', 9)
            self.set_text_color(180, 180, 180)
            self.multi_cell(0, 5, f"[AI_OFFICER]: {clean_ans}")
            self.ln(3)
    
    def _section_recommendations(self):
        """Strategic Recommendations"""
        self.ln(5)
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(0, 255, 144)
        self.cell(0, 10, 'V. STRATEGIC RECOMMENDATIONS', 0, 1)
        self.ln(3)
        
        self.set_font('helvetica', '', 11)
        self.set_text_color(255, 255, 255)
        
        recommendations = [
            f"Deploy primary assets to {self.stats.get('best_platform', 'N/A')} sector for optimal ROI",
            "Maintain current engagement velocity through consistent posting schedule",
            "Leverage peak activity periods identified in temporal analysis",
            "Monitor emerging platforms for strategic expansion opportunities",
            "Implement A/B testing protocols for content optimization"
        ]
        
        for i, rec in enumerate(recommendations, 1):
            self.multi_cell(0, 6, f"{i}. {rec}")
            self.ln(2)
    
    def _section_appendix(self):
        """Appendix with metadata"""
        self.add_page()
        self.set_fill_color(10, 10, 25)
        self.rect(0, 0, 210, 297, 'F')
        
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'APPENDIX: REPORT METADATA', 0, 1)
        self.ln(5)
        
        self.set_font('helvetica', '', 10)
        self.set_text_color(200, 200, 200)
        
        metadata = [
            f"Report Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC",
            f"Data Points Analyzed: {len(self.df):,}",
            f"Date Range: {self.stats.get('date_range', 'N/A')}",
            f"Platforms Covered: {', '.join(self.df['Platform'].unique())}",
            f"Analysis Engine: InsightSphere AI v2.0",
            "Classification: CONFIDENTIAL",
            "Distribution: RESTRICTED"
        ]
        
        for item in metadata:
            self.multi_cell(0, 6, f"• {item}")
            self.ln(1)
    
    def cleanup(self):
        """Clean up temporary files"""
        for temp_file in self.temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except:
                pass


def generate_full_pdf_wrapper(df: pd.DataFrame, stats: dict, charts: List, ai_obj) -> bytes:
    """
    Generate PDF report and return as bytes
    
    Args:
        df: Data dataframe
        stats: Statistics dictionary
        charts: List of chart figures
        ai_obj: AI logic instance
        
    Returns:
        PDF content as bytes
    """
    try:
        pdf = MissionReport(df, stats, charts)
        pdf.generate_report(ai_obj)
        pdf_bytes = pdf.output(dest="S").encode("latin1")
        pdf.cleanup()
        return pdf_bytes
    except Exception as e:
        # Create error PDF
        error_pdf = FPDF()
        error_pdf.add_page()
        error_pdf.set_font('helvetica', 'B', 16)
        error_pdf.cell(0, 10, f'PDF Generation Error: {str(e)}', 0, 1)
        return error_pdf.output(dest="S").encode("latin1")
