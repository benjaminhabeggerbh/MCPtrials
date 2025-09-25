#!/usr/bin/env python3
"""
Helper script to get the portable absolute path to run_server.py
This can be used in documentation and examples instead of hardcoded paths.
"""
from pathlib import Path
import sys

def get_server_path():
    """Get the absolute path to run_server.py in a portable way."""
    return Path(__file__).parent.absolute() / "run_server.py"

def get_mcp_config_example():
    """Generate a portable MCP configuration example."""
    server_path = get_server_path()
    
    config = {
        "mcpServers": {
            "quote-server": {
                "command": "python3",
                "args": [str(server_path)],
                "env": {}
            }
        }
    }
    
    return config

if __name__ == "__main__":
    import json
    
    print("🚀 MCP Quote Server - Portable Configuration")
    print("=" * 50)
    print()
    print("Server path:", get_server_path())
    print()
    print("MCP Configuration:")
    print(json.dumps(get_mcp_config_example(), indent=2))
    print()
    print("⚠️  Copy the above configuration to your MCP client config file:")
    print("   • Linux/Mac: ~/.cursor/mcp.json")
    print("   • Windows: %APPDATA%\\Cursor\\mcp.json")
