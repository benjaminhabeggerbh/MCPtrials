#!/bin/bash
# Cursor MCP Setup Script for Quote Server
# Automatically configures Cursor IDE to use the MCP Quote Server

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 MCP Quote Server - Cursor Setup${NC}"
echo "=================================================="
echo ""

# Get the absolute path to the project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERVER_PATH="$PROJECT_DIR/run_server.py"

echo -e "${BLUE}📍 Project Location:${NC} $PROJECT_DIR"

# Verify run_server.py exists
if [[ ! -f "$SERVER_PATH" ]]; then
    echo -e "${RED}❌ Error: run_server.py not found at $SERVER_PATH${NC}"
    echo "Make sure you're running this script from the MCPtrials directory."
    exit 1
fi

# Determine Cursor config location based on OS
if [[ "$OSTYPE" == "linux-gnu"* ]] || [[ "$OSTYPE" == "darwin"* ]]; then
    # Linux or macOS
    CURSOR_CONFIG_DIR="$HOME/.cursor"
    MCP_CONFIG_FILE="$CURSOR_CONFIG_DIR/mcp.json"
elif [[ "$OSTYPE" == "cygwin" ]] || [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
    # Windows
    CURSOR_CONFIG_DIR="$APPDATA/Cursor"
    MCP_CONFIG_FILE="$CURSOR_CONFIG_DIR/mcp.json"
else
    echo -e "${RED}❌ Unsupported operating system: $OSTYPE${NC}"
    echo "Please manually create the MCP configuration."
    echo "Run: python get_portable_path.py"
    exit 1
fi

echo -e "${BLUE}📁 Cursor Config:${NC} $MCP_CONFIG_FILE"

# Create cursor config directory if it doesn't exist
mkdir -p "$CURSOR_CONFIG_DIR"

# Backup existing config if it exists
if [[ -f "$MCP_CONFIG_FILE" ]]; then
    BACKUP_FILE="$MCP_CONFIG_FILE.backup.$(date +%Y%m%d_%H%M%S)"
    echo -e "${YELLOW}📋 Backing up existing config to:${NC} $BACKUP_FILE"
    cp "$MCP_CONFIG_FILE" "$BACKUP_FILE"
    
    # Parse existing config and merge
    echo -e "${BLUE}🔧 Merging with existing MCP configuration...${NC}"
    
    # Use Python to merge JSON configs properly
    python3 << EOF
import json
import sys
from pathlib import Path

config_file = Path("$MCP_CONFIG_FILE")
server_path = "$SERVER_PATH"

# Load existing config
try:
    with open(config_file) as f:
        config = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    config = {"mcpServers": {}}

# Ensure mcpServers exists
if "mcpServers" not in config:
    config["mcpServers"] = {}

# Add or update quote-server
config["mcpServers"]["quote-server"] = {
    "command": "python3",
    "args": [server_path],
    "env": {}
}

# Write updated config
with open(config_file, 'w') as f:
    json.dump(config, f, indent=2)

print(f"✓ Updated MCP configuration with quote-server")
EOF

else
    # Create new config file
    echo -e "${BLUE}📝 Creating new MCP configuration...${NC}"
    
    cat > "$MCP_CONFIG_FILE" << EOF
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["$SERVER_PATH"],
      "env": {}
    }
  }
}
EOF
fi

echo ""
echo -e "${GREEN}✅ Setup Complete!${NC}"
echo ""
echo "📋 Configuration Summary:"
echo "   • Server Path: $SERVER_PATH"
echo "   • Config File: $MCP_CONFIG_FILE"
echo ""
echo -e "${YELLOW}⚠️  Next Steps:${NC}"
echo "   1. Restart Cursor IDE completely"
echo "   2. Test the integration by asking:"
echo "      • \"What's the quote of the day?\""
echo "      • \"Give me a random programming quote\""
echo "      • \"Show me all quote categories\""
echo ""
echo -e "${BLUE}🧪 Testing Server (optional):${NC}"
echo "   Run: python test_server.py"
echo ""
echo -e "${BLUE}📖 More Info:${NC}"
echo "   • Demo: python quick_demo.py"
echo "   • Docs: README.md"
echo ""

# Offer to test the server
read -p "Would you like to test the server now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${BLUE}🧪 Running server tests...${NC}"
    python3 test_server.py
fi

echo -e "${GREEN}🎉 MCP Quote Server is ready to use with Cursor!${NC}"
