"""
Tests for quick_demo.py functionality.
"""
import pytest
from unittest.mock import patch, Mock
import sys
from io import StringIO


class TestQuickDemo:
    """Test cases for quick_demo functionality."""
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_demo_quotes_function(self, mock_backend_class, mock_stdout):
        """Test the demo_quotes function produces expected output."""
        from quick_demo import demo_quotes
        
        # Mock the backend instance and its methods
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        # Mock return values
        mock_backend.get_quote_of_the_day.return_value = {
            "text": "Test daily quote",
            "author": "Test Author",
            "category": "wisdom",
            "date": "2024-01-15"
        }
        
        mock_backend.get_available_categories.return_value = ["programming", "humor", "wisdom"]
        
        mock_backend.get_random_quote.side_effect = [
            {"text": "Programming quote", "author": "Code Master", "category": "programming"},
            {"text": "Humor quote", "author": "Comedy King", "category": "humor"},
            {"text": "Wisdom quote", "author": "Wise Sage", "category": "wisdom"}
        ]
        
        mock_backend.get_quote_count.return_value = 20
        
        # Call the function
        demo_quotes()
        
        output = mock_stdout.getvalue()
        
        # Check for expected content in output
        assert "MCP Quote Server - Live Demo" in output
        assert "QUOTE OF THE DAY:" in output
        assert "Test daily quote" in output
        assert "Test Author" in output
        assert "RANDOM QUOTES BY CATEGORY:" in output
        assert "PROGRAMMING:" in output
        assert "HUMOR:" in output
        assert "WISDOM:" in output
        assert "Programming quote" in output
        assert "Humor quote" in output  
        assert "Wisdom quote" in output
        assert "COLLECTION STATS:" in output
        assert "Total quotes: 20" in output
        assert "Categories: 3" in output
        assert "MCP SERVER READY!" in output
        assert "quote-server" in output
        assert "run_server.py" in output
        
        # Verify backend methods were called correctly
        mock_backend.get_quote_of_the_day.assert_called_once()
        mock_backend.get_available_categories.assert_called_once()
        assert mock_backend.get_random_quote.call_count == 3
        mock_backend.get_quote_count.assert_called_once()
        
        # Check that get_random_quote was called with each category
        expected_categories = ["programming", "humor", "wisdom"]
        actual_calls = [call[0][0] for call in mock_backend.get_random_quote.call_args_list]
        assert actual_calls == expected_categories
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_demo_quotes_with_empty_categories(self, mock_backend_class, mock_stdout):
        """Test demo_quotes handles empty categories gracefully."""
        from quick_demo import demo_quotes
        
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        # Mock with empty categories
        mock_backend.get_quote_of_the_day.return_value = {
            "text": "Daily quote",
            "author": "Author",
            "category": "general",
            "date": "2024-01-15"
        }
        
        mock_backend.get_available_categories.return_value = []
        mock_backend.get_quote_count.return_value = 0
        
        # Should not raise an exception
        demo_quotes()
        
        output = mock_stdout.getvalue()
        
        # Should still have basic structure
        assert "MCP Quote Server - Live Demo" in output
        assert "QUOTE OF THE DAY:" in output
        assert "Daily quote" in output
        assert "Total quotes: 0" in output
        assert "Categories: 0" in output
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_demo_quotes_with_many_categories(self, mock_backend_class, mock_stdout):
        """Test demo_quotes works with many categories."""
        from quick_demo import demo_quotes
        
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        # Create many categories
        many_categories = [f"category_{i}" for i in range(10)]
        
        mock_backend.get_quote_of_the_day.return_value = {
            "text": "Daily quote",
            "author": "Author",
            "category": "general",
            "date": "2024-01-15"
        }
        
        mock_backend.get_available_categories.return_value = many_categories
        
        # Mock get_random_quote to return different quotes for each category
        mock_quotes = [
            {"text": f"Quote {i}", "author": f"Author {i}", "category": cat}
            for i, cat in enumerate(many_categories)
        ]
        mock_backend.get_random_quote.side_effect = mock_quotes
        
        mock_backend.get_quote_count.return_value = 100
        
        demo_quotes()
        
        output = mock_stdout.getvalue()
        
        # Should contain all categories
        for category in many_categories:
            assert category.upper() in output
        
        # Should have called get_random_quote for each category
        assert mock_backend.get_random_quote.call_count == len(many_categories)
        
        # Should show correct stats
        assert "Total quotes: 100" in output
        assert f"Categories: {len(many_categories)}" in output
    
    def test_demo_quotes_backend_creation(self):
        """Test that demo_quotes creates a QuotesBackend instance."""
        from quick_demo import demo_quotes
        
        with patch('quick_demo.QuotesBackend') as mock_backend_class:
            with patch('sys.stdout', new_callable=StringIO):
                # Mock the backend instance
                mock_backend = Mock()
                mock_backend_class.return_value = mock_backend
                
                # Set up minimal mock returns to prevent errors
                mock_backend.get_quote_of_the_day.return_value = {
                    "text": "Test", "author": "Test", "category": "test", "date": "2024-01-15"
                }
                mock_backend.get_available_categories.return_value = []
                mock_backend.get_quote_count.return_value = 0
                
                demo_quotes()
                
                # Verify backend was created
                mock_backend_class.assert_called_once()
    
    def test_main_entry_point(self):
        """Test the if __name__ == '__main__' entry point."""
        # This test ensures the entry point structure is correct
        import quick_demo
        
        # Verify the demo_quotes function exists and is callable
        assert hasattr(quick_demo, 'demo_quotes')
        assert callable(quick_demo.demo_quotes)
        
        # Verify the file structure supports the entry point
        with open(quick_demo.__file__) as f:
            content = f.read()
            assert 'if __name__ == "__main__":' in content
            assert 'demo_quotes()' in content
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_function_with_real_backend(self, mock_stdout):
        """Test the main function with real QuotesBackend (integration test)."""
        from quick_demo import demo_quotes
        
        # This uses the real backend - should work without mocking
        demo_quotes()
        
        output = mock_stdout.getvalue()
        
        # Should contain real quote content
        assert "MCP Quote Server - Live Demo" in output
        assert "QUOTE OF THE DAY:" in output
        assert "RANDOM QUOTES BY CATEGORY:" in output
        assert "COLLECTION STATS:" in output
        assert "MCP SERVER READY!" in output
        
        # Should have some real categories from the backend
        real_categories = ["programming", "humor", "wisdom", "motivation", "life", "work", "technology"]
        category_found = any(cat.upper() in output for cat in real_categories)
        assert category_found, "Should contain at least one real category"


class TestQuickDemoErrorHandling:
    """Test error handling in quick_demo."""
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_backend_error_handling(self, mock_backend_class, mock_stdout):
        """Test that demo handles backend errors gracefully."""
        from quick_demo import demo_quotes
        
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        # Mock an exception
        mock_backend.get_quote_of_the_day.side_effect = Exception("Backend error")
        
        # Should propagate the exception (this is expected behavior)
        with pytest.raises(Exception, match="Backend error"):
            demo_quotes()
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_partial_backend_failure(self, mock_backend_class, mock_stdout):
        """Test handling when some backend methods fail."""
        from quick_demo import demo_quotes
        
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        # Mock successful daily quote but failed categories
        mock_backend.get_quote_of_the_day.return_value = {
            "text": "Daily quote",
            "author": "Author", 
            "category": "test",
            "date": "2024-01-15"
        }
        
        mock_backend.get_available_categories.side_effect = Exception("Categories error")
        
        # Should propagate the exception
        with pytest.raises(Exception, match="Categories error"):
            demo_quotes()


class TestQuickDemoOutput:
    """Test specific output formatting in quick_demo."""
    
    @patch('sys.stdout', new_callable=StringIO)
    @patch('quick_demo.QuotesBackend')
    def test_output_formatting(self, mock_backend_class, mock_stdout):
        """Test that output is properly formatted."""
        from quick_demo import demo_quotes
        
        mock_backend = Mock()
        mock_backend_class.return_value = mock_backend
        
        mock_backend.get_quote_of_the_day.return_value = {
            "text": "Daily quote with \"quotes\"",
            "author": "Author Name",
            "category": "wisdom",
            "date": "2024-01-15"
        }
        
        mock_backend.get_available_categories.return_value = ["programming"]
        
        mock_backend.get_random_quote.return_value = {
            "text": "Programming quote",
            "author": "Programmer",
            "category": "programming"
        }
        
        mock_backend.get_quote_count.return_value = 42
        
        demo_quotes()
        
        output = mock_stdout.getvalue()
        
        # Check specific formatting
        assert '"Daily quote with "quotes""' in output
        assert "— Author Name (wisdom)" in output
        assert "📂 PROGRAMMING:" in output
        assert '"Programming quote"' in output
        assert "— Programmer" in output
        assert "Total quotes: 42" in output
        assert "Categories: 1" in output
        assert "Categories: programming" in output
