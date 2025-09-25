"""
Tests for demo_client.py functionality.
"""
import pytest
from unittest.mock import patch, Mock
import json
import sys
from io import StringIO


class TestSimpleMCPClient:
    """Test cases for SimpleMCPClient class."""
    
    def test_initialization(self):
        """Test SimpleMCPClient initializes correctly."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        assert client.request_id == 1
    
    def test_create_request_without_params(self):
        """Test creating a request without parameters."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        request = client.create_request("test_method")
        
        assert request["jsonrpc"] == "2.0"
        assert request["id"] == 1
        assert request["method"] == "test_method"
        assert "params" not in request
        
        # Check that request_id increments
        assert client.request_id == 2
    
    def test_create_request_with_params(self):
        """Test creating a request with parameters."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        params = {"key": "value", "number": 42}
        request = client.create_request("test_method", params)
        
        assert request["jsonrpc"] == "2.0"
        assert request["id"] == 1
        assert request["method"] == "test_method"
        assert request["params"] == params
    
    def test_request_id_increments(self):
        """Test that request ID increments with each request."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        
        request1 = client.create_request("method1")
        request2 = client.create_request("method2")
        request3 = client.create_request("method3")
        
        assert request1["id"] == 1
        assert request2["id"] == 2
        assert request3["id"] == 3
        assert client.request_id == 4
    
    def test_demo_requests(self):
        """Test demo_requests generates correct requests."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        requests = client.demo_requests()
        
        # Should return a list of requests
        assert isinstance(requests, list)
        assert len(requests) == 6  # Based on the code, there are 6 requests
        
        # Check first request (initialize)
        init_request = requests[0]
        assert init_request["method"] == "initialize"
        assert "params" in init_request
        assert init_request["params"]["protocolVersion"] == "2024-11-05"
        assert "capabilities" in init_request["params"]
        assert "clientInfo" in init_request["params"]
        
        # Check tools/list request
        tools_request = requests[1]
        assert tools_request["method"] == "tools/list"
        
        # Check resources/list request
        resources_request = requests[2]
        assert resources_request["method"] == "resources/list"
        
        # Check tools/call requests
        quote_of_day_request = requests[3]
        assert quote_of_day_request["method"] == "tools/call"
        assert quote_of_day_request["params"]["name"] == "get_quote_of_the_day"
        
        random_quote_request = requests[4]
        assert random_quote_request["method"] == "tools/call"
        assert random_quote_request["params"]["name"] == "get_random_quote"
        assert random_quote_request["params"]["arguments"]["category"] == "programming"
        
        # Check resources/read request
        resource_request = requests[5]
        assert resource_request["method"] == "resources/read"
        assert resource_request["params"]["uri"] == "quotes://daily"
        
        # All requests should have unique IDs
        ids = [req["id"] for req in requests]
        assert len(ids) == len(set(ids))  # All unique
    
    def test_demo_requests_json_serializable(self):
        """Test that demo requests can be serialized to JSON."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        requests = client.demo_requests()
        
        # Should be able to serialize all requests to JSON
        for request in requests:
            json_str = json.dumps(request)
            # Should be able to deserialize back
            parsed = json.loads(json_str)
            assert parsed == request


class TestDemoClientMain:
    """Test cases for demo_client main function."""
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_function(self, mock_stdout):
        """Test the main function produces expected output."""
        from demo_client import main
        
        main()
        
        output = mock_stdout.getvalue()
        
        # Check for expected content in output
        assert "MCP Quote Server Demo Client" in output
        assert "Sample MCP requests" in output
        assert "initialize" in output
        assert "tools/list" in output
        assert "resources/list" in output
        assert "get_quote_of_the_day" in output
        assert "get_random_quote" in output
        assert "quotes://daily" in output
        assert "python run_server.py" in output
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_function_json_output(self, mock_stdout):
        """Test that main function outputs valid JSON."""
        from demo_client import main
        
        main()
        
        output = mock_stdout.getvalue()
        
        # Should contain JSON structures
        assert '"jsonrpc": "2.0"' in output
        assert '"method":' in output
        assert '"id":' in output
        
        # Should contain all expected methods
        expected_methods = [
            "initialize",
            "tools/list", 
            "resources/list",
            "tools/call"  # appears twice
        ]
        
        for method in expected_methods:
            assert method in output
    
    def test_main_entry_point(self):
        """Test the if __name__ == '__main__' entry point."""
        # This test ensures the entry point structure is correct
        # We can't easily test exec() of the whole file due to imports
        import demo_client
        
        # Verify the main function exists and is callable
        assert hasattr(demo_client, 'main')
        assert callable(demo_client.main)
        
        # Verify the file structure supports the entry point
        with open(demo_client.__file__) as f:
            content = f.read()
            assert 'if __name__ == "__main__":' in content
            assert 'main()' in content


class TestDemoClientIntegration:
    """Integration tests for demo_client."""
    
    def test_client_request_flow(self):
        """Test a complete client request flow."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        
        # Simulate a typical MCP interaction flow
        init_request = client.create_request("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}}
        })
        
        tools_request = client.create_request("tools/list")
        
        call_request = client.create_request("tools/call", {
            "name": "get_random_quote",
            "arguments": {"category": "programming"}
        })
        
        # Verify the flow
        assert init_request["id"] == 1
        assert tools_request["id"] == 2
        assert call_request["id"] == 3
        
        assert init_request["method"] == "initialize"
        assert tools_request["method"] == "tools/list"
        assert call_request["method"] == "tools/call"
    
    def test_all_demo_requests_valid_mcp(self):
        """Test that all demo requests follow MCP protocol format."""
        from demo_client import SimpleMCPClient
        
        client = SimpleMCPClient()
        requests = client.demo_requests()
        
        for request in requests:
            # All requests must have these fields
            assert "jsonrpc" in request
            assert "id" in request
            assert "method" in request
            
            # Check JSONRPC version
            assert request["jsonrpc"] == "2.0"
            
            # Check ID is positive integer
            assert isinstance(request["id"], int)
            assert request["id"] > 0
            
            # Check method is string
            assert isinstance(request["method"], str)
            assert len(request["method"]) > 0
            
            # If params exist, should be dict
            if "params" in request:
                assert isinstance(request["params"], dict)
