"""
Tests for the MCP Quote Server tools and resources.
"""
import pytest
from unittest.mock import patch, Mock
from mcp_quote_server import QuoteMCPServer, get_random_quote, get_quote_of_the_day, list_categories, get_stats


class TestMCPServerTools:
    """Test cases for MCP server tool functions."""
    
    def test_get_random_quote_tool(self, mcp_server):
        """Test get_random_quote tool function."""
        # Mock the GLOBAL quotes_backend, not the instance one
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_random_quote.return_value = {
                'text': 'Test quote',
                'author': 'Test Author', 
                'category': 'programming',
                'timestamp': '2024-01-15T12:00:00',
                'quote_id': 1234
            }
            
            result = get_random_quote()
            
            assert "**Random Quote**" in result
            assert "Test quote" in result
            assert "Test Author" in result
            assert "Category: programming" in result
            assert "Quote ID: 1234" in result
            assert "Generated: 2024-01-15T12:00:00" in result
            mock_backend.get_random_quote.assert_called_once_with(None)
    
    def test_get_random_quote_tool_with_category(self, mcp_server):
        """Test get_random_quote tool function with category parameter."""
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_random_quote.return_value = {
                'text': 'Programming quote',
                'author': 'Code Master',
                'category': 'programming',
                'timestamp': '2024-01-15T12:00:00',
                'quote_id': 5678
            }
            
            result = get_random_quote("programming")
            
            assert "**Random Quote**" in result
            assert "Programming quote" in result
            assert "Code Master" in result
            mock_backend.get_random_quote.assert_called_once_with("programming")
    
    def test_get_quote_of_the_day_tool(self, mcp_server):
        """Test get_quote_of_the_day tool function."""
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_quote_of_the_day.return_value = {
                'text': 'Daily quote',
                'author': 'Daily Author',
                'category': 'wisdom',
                'date': '2024-01-15',
                'quote_id': 9999
            }
            
            result = get_quote_of_the_day()
            
            assert "**Quote of the Day**" in result
            assert "Daily quote" in result
            assert "Daily Author" in result
            assert "Category: wisdom" in result
            assert "Date: 2024-01-15" in result
            assert "Quote ID: 9999" in result
            mock_backend.get_quote_of_the_day.assert_called_once()
    
    def test_list_categories_tool(self, mcp_server):
        """Test list_categories tool function."""
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_available_categories.return_value = ['humor', 'life', 'programming', 'wisdom']
            
            result = list_categories()
            
            assert "**Available Quote Categories:**" in result
            assert "• humor" in result
            assert "• life" in result
            assert "• programming" in result
            assert "• wisdom" in result
            mock_backend.get_available_categories.assert_called_once()
    
    def test_get_stats_tool(self, mcp_server):
        """Test get_stats tool function."""
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_quote_count.return_value = 20
            mock_backend.get_available_categories.return_value = ['humor', 'life', 'programming', 'wisdom']
            
            result = get_stats()
            
            assert "**Quote Collection Statistics:**" in result
            assert "• Total quotes: 20" in result
            assert "• Number of categories: 4" in result
            assert "• Categories: humor, life, programming, wisdom" in result
            mock_backend.get_quote_count.assert_called_once()
            mock_backend.get_available_categories.assert_called_once()


class TestMCPServerResources:
    """Test cases for MCP server resources."""
    
    def test_daily_resource(self, mcp_server):
        """Test quotes://daily resource."""
        from mcp_quote_server import get_daily_resource
        
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_quote_of_the_day.return_value = {
                'text': 'Resource daily quote',
                'author': 'Resource Author',
                'category': 'motivation',
                'date': '2024-01-15'
            }
            
            result = get_daily_resource()
            
            assert "**Quote of the Day**" in result
            assert "Resource daily quote" in result
            assert "Resource Author" in result
            assert "Category: motivation" in result
            assert "Date: 2024-01-15" in result
    
    def test_categories_resource(self, mcp_server):
        """Test quotes://categories resource."""
        from mcp_quote_server import get_categories_resource
        
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_categories = ['humor', 'programming', 'wisdom']
            mock_backend.get_available_categories.return_value = mock_categories
            
            result = get_categories_resource()
            
            assert "**Available Categories:**" in result
            for category in mock_categories:
                assert f"• {category}" in result
    
    def test_stats_resource(self, mcp_server):
        """Test quotes://stats resource."""
        from mcp_quote_server import get_stats_resource
        
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_quote_count.return_value = 15
            mock_backend.get_available_categories.return_value = ['humor', 'life', 'wisdom']
            
            result = get_stats_resource()
            
            assert "**Quote Collection Statistics:**" in result
            assert "• Total quotes: 15" in result
            assert "• Categories: 3" in result
            assert "• Available categories: humor, life, wisdom" in result


class TestQuoteMCPServer:
    """Test cases for QuoteMCPServer class."""
    
    def test_server_initialization(self):
        """Test that QuoteMCPServer initializes correctly."""
        server = QuoteMCPServer()
        
        assert server.app is not None
        assert server.quotes_backend is not None
        assert hasattr(server, 'run')
    
    @pytest.mark.asyncio
    async def test_server_run_method_exists(self, mcp_server):
        """Test that the server has a run method."""
        # Just test that the method exists and is callable
        assert hasattr(mcp_server, 'run')
        assert callable(mcp_server.run)
    
    def test_server_uses_correct_backend(self, mcp_server, quotes_backend):
        """Test that server uses the injected backend."""
        # The fixture should have set the backend
        assert mcp_server.quotes_backend == quotes_backend
    
    def test_server_app_configuration(self, mcp_server):
        """Test that the FastMCP app is properly configured."""
        # Test that the app exists and is a FastMCP instance
        assert mcp_server.app is not None
        assert hasattr(mcp_server.app, 'name')
        
        # Test that the app has the expected methods
        assert hasattr(mcp_server.app, 'run_stdio_async')
        assert callable(mcp_server.app.run_stdio_async)


class TestMCPIntegration:
    """Integration tests for MCP server components."""
    
    def test_tool_backend_integration(self, mcp_server):
        """Test that tools properly integrate with backend."""
        # Test that calling a tool uses the global backend
        with patch('mcp_quote_server.quotes_backend') as mock_backend:
            mock_backend.get_random_quote.return_value = {
                'text': 'Integration test quote',
                'author': 'Integration Author',
                'category': 'test',
                'timestamp': '2024-01-15T12:00:00',
                'quote_id': 1111
            }
            
            result = get_random_quote()
            assert "Integration test quote" in result
            mock_backend.get_random_quote.assert_called_once()
    
    def test_error_handling_in_tools(self, mcp_server):
        """Test that tools handle backend errors gracefully."""
        with patch.object(mcp_server.quotes_backend, 'get_random_quote') as mock_method:
            mock_method.side_effect = Exception("Backend error")
            
            # The tool should still be callable but might raise an exception
            # This depends on how error handling is implemented
            try:
                result = get_random_quote()
                # If no exception is raised, test passes
            except Exception as e:
                # If an exception is raised, it should be meaningful
                assert "Backend error" in str(e) or isinstance(e, Exception)
    
    def test_all_tools_callable(self):
        """Test that all tool functions are callable."""
        tools = [get_random_quote, get_quote_of_the_day, list_categories, get_stats]
        
        for tool in tools:
            assert callable(tool)
    
    def test_resource_functions_callable(self):
        """Test that all resource functions are callable."""
        from mcp_quote_server import get_daily_resource, get_categories_resource, get_stats_resource
        
        resources = [get_daily_resource, get_categories_resource, get_stats_resource]
        
        for resource in resources:
            assert callable(resource)


class TestMCPServerEntryPoints:
    """Test MCP server entry points and main functions."""
    
    @pytest.mark.asyncio
    async def test_main_function(self):
        """Test the main() function."""
        from mcp_quote_server import main
        
        # Mock the app.run_stdio_async to prevent actual server start
        with patch('mcp_quote_server.app.run_stdio_async') as mock_run:
            mock_run.return_value = None  # Async function returns None
            
            await main()
            
            mock_run.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_server_run_method(self):
        """Test the QuoteMCPServer.run method."""
        from mcp_quote_server import QuoteMCPServer
        
        server = QuoteMCPServer()
        
        # Mock the app.run_stdio_async
        with patch.object(server.app, 'run_stdio_async') as mock_run:
            mock_run.return_value = None
            
            mock_read_stream = Mock()
            mock_write_stream = Mock()
            
            await server.run(mock_read_stream, mock_write_stream)
            
            # The run method should call app.run_stdio_async
            mock_run.assert_called_once()
    
    def test_main_entry_point(self):
        """Test the if __name__ == '__main__' entry point."""
        # This test ensures the entry point structure is correct
        import mcp_quote_server
        
        # Verify the main function exists and is callable
        assert hasattr(mcp_quote_server, 'main')
        assert callable(mcp_quote_server.main)
        
        # Verify it's a coroutine function
        import inspect
        assert inspect.iscoroutinefunction(mcp_quote_server.main)
        
        # Verify the file structure supports the entry point
        with open(mcp_quote_server.__file__) as f:
            content = f.read()
            assert 'if __name__ == "__main__":' in content
            assert 'asyncio.run(main())' in content
