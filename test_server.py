#!/usr/bin/env python3
"""
Simple test script to verify MCP server functionality.
"""
import asyncio
import sys
from pathlib import Path
from mcp_quote_server import QuoteMCPServer


async def test_server_initialization():
    """Test that the MCP server initializes correctly."""
    print("Testing MCP server initialization...")
    
    try:
        server = QuoteMCPServer()
        print("✓ Server initialized successfully")
        
        # Test that the backend is working
        quote = server.quotes_backend.get_quote_of_the_day()
        print(f"✓ Quote of the day: \"{quote['text']}\" - {quote['author']}")
        
        # Test random quote
        random_quote = server.quotes_backend.get_random_quote("programming")
        print(f"✓ Random programming quote: \"{random_quote['text']}\" - {random_quote['author']}")
        
        # Test categories
        categories = server.quotes_backend.get_available_categories()
        print(f"✓ Available categories: {categories}")
        
        # Test stats
        count = server.quotes_backend.get_quote_count()
        print(f"✓ Total quotes available: {count}")
        
        print("\n🎉 All basic functionality tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Server test failed: {e}")
        return False


async def main():
    """Run the tests."""
    print("=" * 50)
    print("MCP Quote Server Test Suite")
    print("=" * 50)
    
    success = await test_server_initialization()
    
    if success:
        print("\n" + "=" * 50)
        print("✅ MCP Server is ready for use!")
        print("=" * 50)
        print("\nTo run the server:")
        print("  python run_server.py")
        print("  or")
        print("  python mcp_quote_server.py")
        print("\nExample client configuration:")
        print('  "quote-server": {')
        print('    "command": "python",')
        print(f'    "args": ["{Path(__file__).parent.absolute() / "run_server.py"}"]')
        print('  }')
    else:
        print("\n❌ Tests failed - please check the implementation")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
