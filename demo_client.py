#!/usr/bin/env python3
"""
Simple demo client to test MCP server functionality.
This simulates basic MCP protocol interactions.
"""
import asyncio
import json
import sys
from typing import Dict, Any


class SimpleMCPClient:
    """Simple MCP client for testing the quote server."""
    
    def __init__(self):
        self.request_id = 1
    
    def create_request(self, method: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Create an MCP request message."""
        request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": method
        }
        if params:
            request["params"] = params
        
        self.request_id += 1
        return request
    
    def demo_requests(self):
        """Generate demo MCP requests to test the server."""
        requests = [
            # Initialize the connection
            self.create_request("initialize", {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {},
                    "resources": {}
                },
                "clientInfo": {
                    "name": "demo-client",
                    "version": "1.0.0"
                }
            }),
            
            # List available tools
            self.create_request("tools/list"),
            
            # List available resources
            self.create_request("resources/list"),
            
            # Call get_quote_of_the_day tool
            self.create_request("tools/call", {
                "name": "get_quote_of_the_day",
                "arguments": {}
            }),
            
            # Call get_random_quote tool with category
            self.create_request("tools/call", {
                "name": "get_random_quote", 
                "arguments": {"category": "programming"}
            }),
            
            # Read a resource
            self.create_request("resources/read", {
                "uri": "quotes://daily"
            })
        ]
        
        return requests


def main():
    """Demo the MCP client interactions."""
    print("🎯 MCP Quote Server Demo Client")
    print("=" * 40)
    
    client = SimpleMCPClient()
    demo_requests = client.demo_requests()
    
    print("📝 Sample MCP requests that would be sent to the server:")
    print()
    
    for i, request in enumerate(demo_requests, 1):
        print(f"Request {i}: {request['method']}")
        print(f"   {json.dumps(request, indent=2)}")
        print()
    
    print("💡 These requests demonstrate:")
    print("   ✓ Server initialization")
    print("   ✓ Tool discovery (tools/list)")
    print("   ✓ Resource discovery (resources/list)")
    print("   ✓ Tool execution (get_quote_of_the_day)")
    print("   ✓ Tool with parameters (get_random_quote)")
    print("   ✓ Resource reading (quotes://daily)")
    print()
    print("🚀 To run the actual server:")
    print("   python run_server.py")


if __name__ == "__main__":
    main()
