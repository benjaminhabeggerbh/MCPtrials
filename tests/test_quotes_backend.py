"""
Tests for the QuotesBackend class.
"""
import pytest
from datetime import datetime
from unittest.mock import patch
from quotes_backend import QuotesBackend, Quote


class TestQuotesBackend:
    """Test cases for QuotesBackend functionality."""
    
    def test_initialization(self):
        """Test that QuotesBackend initializes with quotes."""
        backend = QuotesBackend()
        assert len(backend.quotes) > 0
        assert all(isinstance(quote, Quote) for quote in backend.quotes)
    
    def test_get_random_quote_structure(self, quotes_backend, quote_response_schema):
        """Test that get_random_quote returns properly structured response."""
        result = quotes_backend.get_random_quote()
        
        # Check required keys are present
        for key in quote_response_schema["required_keys"]:
            assert key in result
        
        # Check data types
        assert isinstance(result["text"], str)
        assert isinstance(result["author"], str)
        assert isinstance(result["category"], str)
        assert isinstance(result["timestamp"], str)
        assert isinstance(result["quote_id"], int)
    
    def test_get_random_quote_no_category_filter(self, quotes_backend, fixed_random):
        """Test get_random_quote without category filter."""
        result = quotes_backend.get_random_quote()
        
        # With fixed_random fixture, should return first quote
        expected_quote = quotes_backend.quotes[0]
        assert result["text"] == expected_quote.text
        assert result["author"] == expected_quote.author
        assert result["category"] == expected_quote.category
    
    def test_get_random_quote_with_valid_category(self, quotes_backend):
        """Test get_random_quote with valid category filter."""
        category = "programming"
        result = quotes_backend.get_random_quote(category)
        
        assert result["category"] == category
    
    def test_get_random_quote_with_invalid_category(self, quotes_backend, fixed_random):
        """Test get_random_quote with invalid category falls back to all quotes."""
        result = quotes_backend.get_random_quote("nonexistent")
        
        # Should fallback to all quotes and return first one due to fixed_random
        expected_quote = quotes_backend.quotes[0]
        assert result["text"] == expected_quote.text
    
    def test_get_random_quote_case_insensitive(self, quotes_backend):
        """Test that category filtering is case insensitive."""
        result1 = quotes_backend.get_random_quote("PROGRAMMING")
        result2 = quotes_backend.get_random_quote("programming")
        
        assert result1["category"] == result2["category"] == "programming"
    
    def test_get_quote_of_the_day_structure(self, quotes_backend, quote_response_schema):
        """Test that get_quote_of_the_day returns properly structured response."""
        result = quotes_backend.get_quote_of_the_day()
        
        # Check required keys
        for key in quote_response_schema["required_keys"]:
            assert key in result
        
        # Check quote of the day specific keys
        assert "date" in result
        assert "is_quote_of_the_day" in result
        assert result["is_quote_of_the_day"] is True
        
        # Check data types
        assert isinstance(result["date"], str)
    
    def test_get_quote_of_the_day_consistency(self, quotes_backend):
        """Test that get_quote_of_the_day returns same quote for same date."""
        with patch('quotes_backend.datetime') as mock_dt:
            test_date = datetime(2024, 1, 15).date()
            mock_dt.now().date.return_value = test_date
            
            result1 = quotes_backend.get_quote_of_the_day()
            result2 = quotes_backend.get_quote_of_the_day()
            
            assert result1["text"] == result2["text"]
            assert result1["author"] == result2["author"]
            assert result1["quote_id"] == result2["quote_id"]
    
    def test_get_quote_of_the_day_different_dates(self, quotes_backend):
        """Test that different dates can produce different quotes."""
        with patch('quotes_backend.datetime') as mock_dt:
            # Test with date 1
            test_date1 = datetime(2024, 1, 15).date()
            mock_dt.now().date.return_value = test_date1
            result1 = quotes_backend.get_quote_of_the_day()
            
            # Test with date 2
            test_date2 = datetime(2024, 1, 16).date()
            mock_dt.now().date.return_value = test_date2
            result2 = quotes_backend.get_quote_of_the_day()
            
            # Results might be the same or different, but structure should be consistent
            assert "date" in result1 and "date" in result2
            assert result1["is_quote_of_the_day"] is True
            assert result2["is_quote_of_the_day"] is True
    
    def test_get_available_categories(self, quotes_backend, category_list):
        """Test get_available_categories returns sorted unique categories."""
        categories = quotes_backend.get_available_categories()
        
        assert isinstance(categories, list)
        assert categories == category_list
        assert len(set(categories)) == len(categories)  # All unique
    
    def test_get_available_categories_empty_backend(self, empty_quotes_backend):
        """Test get_available_categories with no quotes."""
        categories = empty_quotes_backend.get_available_categories()
        
        assert isinstance(categories, list)
        assert len(categories) == 0
    
    def test_get_quote_count(self, quotes_backend, sample_quotes):
        """Test get_quote_count returns correct count."""
        count = quotes_backend.get_quote_count()
        
        assert isinstance(count, int)
        assert count == len(sample_quotes)
    
    def test_get_quote_count_empty_backend(self, empty_quotes_backend):
        """Test get_quote_count with no quotes."""
        count = empty_quotes_backend.get_quote_count()
        
        assert count == 0
    
    def test_quote_id_generation(self, quotes_backend):
        """Test that quote IDs are generated consistently."""
        result1 = quotes_backend.get_random_quote()
        result2 = quotes_backend.get_random_quote()
        
        # IDs should be integers and within expected range
        assert isinstance(result1["quote_id"], int)
        assert isinstance(result2["quote_id"], int)
        assert 0 <= result1["quote_id"] < 10000
        assert 0 <= result2["quote_id"] < 10000
    
    def test_timestamp_format(self, quotes_backend):
        """Test that timestamps are in ISO format."""
        result = quotes_backend.get_random_quote()
        
        # Should be able to parse the timestamp
        try:
            datetime.fromisoformat(result["timestamp"])
        except ValueError:
            pytest.fail("Timestamp is not in valid ISO format")
    
    def test_random_quote_with_no_matching_category(self, quotes_backend, fixed_random):
        """Test behavior when no quotes match the requested category."""
        # This should fallback to all quotes
        result = quotes_backend.get_random_quote("nonexistent_category")
        
        # Should still return a valid quote (fallback behavior)
        assert "text" in result
        assert "author" in result
        assert "category" in result
    
    def test_quote_dataclass_properties(self, sample_quotes):
        """Test Quote dataclass properties."""
        quote = sample_quotes[0]
        
        assert hasattr(quote, 'text')
        assert hasattr(quote, 'author')
        assert hasattr(quote, 'category')
        assert isinstance(quote.text, str)
        assert isinstance(quote.author, str)
        assert isinstance(quote.category, str)
