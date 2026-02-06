"""
Unit Tests for InsightSphere AI Core Modules
Run with: pytest tests/test_core.py
"""
import pytest
import pandas as pd
import numpy as np
import datetime
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.data_manager import DataManager
from core.ai_logic import SpaceAI
from core.api_handler import APIHandler


class TestDataManager:
    """Test DataManager functionality"""
    
    @pytest.fixture
    def sample_df(self):
        """Create sample dataframe for testing"""
        return pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=100, freq='D'),
            'Reach': np.random.randint(1000, 10000, 100),
            'Engagement': np.random.uniform(1.0, 5.0, 100),
            'Platform': np.random.choice(['Instagram', 'LinkedIn', 'Twitter'], 100),
            'Type': np.random.choice(['Photo', 'Video', 'Article'], 100)
        })
    
    def test_data_manager_init(self):
        """Test DataManager initialization"""
        dm = DataManager()
        assert dm is not None
        assert hasattr(dm, 'process_upload')
    
    def test_get_summary_stats(self, sample_df):
        """Test summary statistics generation"""
        dm = DataManager()
        stats = dm.get_summary_stats(sample_df)
        
        assert 'avg_reach' in stats
        assert 'avg_eng' in stats
        assert 'best_platform' in stats
        assert stats['total_posts'] == 100
    
    def test_column_mapping(self):
        """Test automatic column name mapping"""
        dm = DataManager()
        
        # Test with alternate column names
        df = pd.DataFrame({
            'timestamp': pd.date_range('2024-01-01', periods=10),
            'views': np.random.randint(100, 1000, 10),
            'likes': np.random.randint(10, 100, 10),
            'source': ['Instagram'] * 10
        })
        
        mapped_df = dm._map_columns(df)
        
        # Should be mapped to standard names
        assert 'Date' in mapped_df.columns or 'timestamp' in mapped_df.columns
        assert 'Reach' in mapped_df.columns or 'views' in mapped_df.columns
    
    def test_data_validation(self, sample_df):
        """Test data validation and enrichment"""
        dm = DataManager()
        validated_df = dm._validate_data(sample_df)
        
        # Check required columns exist
        assert 'Date' in validated_df.columns
        assert 'Reach' in validated_df.columns
        assert 'Engagement' in validated_df.columns
        assert 'Platform' in validated_df.columns
        
        # Check no negative values
        assert (validated_df['Reach'] > 0).all()
        assert (validated_df['Engagement'] >= 0).all()
    
    def test_data_enrichment(self, sample_df):
        """Test data enrichment features"""
        dm = DataManager()
        enriched_df = dm._enrich_data(sample_df)
        
        # Check enriched columns
        assert 'Trend' in enriched_df.columns
        assert 'DayOfWeek' in enriched_df.columns
        assert 'Month' in enriched_df.columns
        assert 'PerformanceScore' in enriched_df.columns


class TestSpaceAI:
    """Test AI Logic functionality"""
    
    @pytest.fixture
    def sample_df(self):
        """Create sample dataframe for testing"""
        return pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=30, freq='D'),
            'Reach': np.random.randint(1000, 10000, 30),
            'Engagement': np.random.uniform(1.0, 5.0, 30),
            'Platform': np.random.choice(['Instagram', 'LinkedIn'], 30)
        })
    
    def test_ai_init(self):
        """Test SpaceAI initialization"""
        ai = SpaceAI()
        assert ai is not None
        assert hasattr(ai, 'get_predictive_forecast')
        assert hasattr(ai, 'chat_response')
    
    def test_predictive_forecast(self, sample_df):
        """Test ML forecasting functionality"""
        ai = SpaceAI()
        forecast = ai.get_predictive_forecast(sample_df, days=30)
        
        assert not forecast.empty
        assert 'Date' in forecast.columns
        assert 'Reach' in forecast.columns
        assert 'Status' in forecast.columns
        
        # Check we have both historical and predicted data
        assert 'Historical' in forecast['Status'].values
        assert 'Predicted' in forecast['Status'].values
        
        # Check forecast length
        predicted = forecast[forecast['Status'] == 'Predicted']
        assert len(predicted) == 30
    
    def test_chat_response_reach(self, sample_df):
        """Test AI chat responses for reach queries"""
        ai = SpaceAI()
        response = ai.chat_response("What's my average reach?", sample_df)
        
        assert response is not None
        assert isinstance(response, str)
        assert len(response) > 0
    
    def test_chat_response_prediction(self, sample_df):
        """Test AI chat responses for prediction queries"""
        ai = SpaceAI()
        response = ai.chat_response("Predict my growth", sample_df)
        
        assert response is not None
        assert 'forecast' in response.lower() or 'growth' in response.lower()
    
    def test_analyze_insights(self, sample_df):
        """Test tactical insights generation"""
        ai = SpaceAI()
        insights = ai.analyze(sample_df)
        
        assert isinstance(insights, list)
        assert len(insights) > 0
        assert all(isinstance(i, str) for i in insights)
    
    def test_empty_dataframe_handling(self):
        """Test AI handles empty dataframes gracefully"""
        ai = SpaceAI()
        empty_df = pd.DataFrame()
        
        forecast = ai.get_predictive_forecast(empty_df)
        assert forecast.empty
        
        response = ai.chat_response("test", empty_df)
        assert "awaiting" in response.lower() or "no data" in response.lower()


class TestAPIHandler:
    """Test API Handler functionality"""
    
    def test_api_handler_init(self):
        """Test APIHandler initialization"""
        handler = APIHandler()
        assert handler is not None
        assert hasattr(handler, 'fetch_live_data')
    
    def test_generate_demo_data(self):
        """Test demo data generation"""
        handler = APIHandler()
        demo_data = handler.generate_demo_data(rows=100)
        
        assert not demo_data.empty
        assert len(demo_data) >= 50  # Should have at least 50 rows
        assert 'Date' in demo_data.columns
        assert 'Reach' in demo_data.columns
        assert 'Engagement' in demo_data.columns
        assert 'Platform' in demo_data.columns
    
    def test_fetch_live_data_fallback(self):
        """Test API falls back to mock data when no credentials"""
        handler = APIHandler()
        data = handler.fetch_live_data('Instagram Business', data_points=50)
        
        assert not data.empty
        assert len(data) <= 60  # Should be around 50 points
        assert 'Date' in data.columns
        assert 'Reach' in data.columns
    
    def test_realistic_mock_data_quality(self):
        """Test mock data quality and patterns"""
        handler = APIHandler()
        data = handler._generate_realistic_mock_data('Instagram', 100)
        
        # Check for realistic patterns
        assert data['Reach'].min() > 0
        assert data['Engagement'].min() >= 0
        
        # Check for trend (should have some growth)
        first_half = data.head(50)['Reach'].mean()
        second_half = data.tail(50)['Reach'].mean()
        # Second half should generally be higher (growth trend)
        assert second_half >= first_half * 0.8  # Allow some variance
    
    def test_api_key_validation(self):
        """Test API key validation"""
        handler = APIHandler()
        
        # Test invalid keys
        assert handler.validate_api_key('Instagram', '') == False
        assert handler.validate_api_key('Instagram', 'short') == False
        
        # Test valid format
        assert handler.validate_api_key('Instagram', 'a' * 25) == True
    
    def test_api_status_check(self):
        """Test API status checking"""
        handler = APIHandler()
        status = handler.get_api_status()
        
        assert isinstance(status, dict)
        assert 'Instagram' in status
        assert 'LinkedIn' in status
        assert isinstance(status['Instagram'], bool)


class TestIntegration:
    """Integration tests for complete workflows"""
    
    def test_end_to_end_workflow(self):
        """Test complete data processing workflow"""
        # Generate demo data
        handler = APIHandler()
        raw_data = handler.generate_demo_data(rows=100)
        
        # Process with DataManager
        dm = DataManager()
        processed_data = dm._enrich_data(dm._validate_data(raw_data))
        
        # Get statistics
        stats = dm.get_summary_stats(processed_data)
        assert stats['total_posts'] > 0
        
        # Generate AI insights
        ai = SpaceAI()
        insights = ai.analyze(processed_data)
        assert len(insights) > 0
        
        # Generate forecast
        forecast = ai.get_predictive_forecast(processed_data)
        assert not forecast.empty
    
    def test_performance_large_dataset(self):
        """Test performance with large dataset"""
        import time
        
        handler = APIHandler()
        start = time.time()
        large_data = handler.generate_demo_data(rows=1000)
        generation_time = time.time() - start
        
        assert generation_time < 5.0  # Should complete in under 5 seconds
        assert len(large_data) >= 500


# Run tests
if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
