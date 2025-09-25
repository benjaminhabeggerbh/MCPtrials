# 🚀 Quick Setup for New Users

## One-Command Setup

For new users who want to quickly set up the MCP Quote Server with Cursor:

```bash
# Clone or download the project, then:
cd MCPtrials
./setup_cursor_mcp.sh
```

This script will:
- ✅ Detect your operating system (Linux, macOS, Windows)  
- ✅ Find your Cursor configuration directory automatically
- ✅ Backup any existing MCP configuration
- ✅ Add the quote-server to your MCP config (or merge with existing)
- ✅ Use the correct absolute path for your system
- ✅ Test the server (optional)

## Manual Setup (Alternative)

If you prefer to set up manually:

```bash
# Get your system-specific configuration
python get_portable_path.py

# Copy the output to your Cursor MCP config file:
# Linux/Mac: ~/.cursor/mcp.json  
# Windows: %APPDATA%\Cursor\mcp.json
```

## After Setup

1. **Restart Cursor IDE completely**
2. **Test with natural language:**
   - "What's the quote of the day?"
   - "Give me a random programming quote"  
   - "Show me available quote categories"

## Troubleshooting

If the automatic setup doesn't work:
- Run `python test_server.py` to verify the server works
- Check `~/.cursor/mcp.json` was created correctly
- Try the manual setup method above
- See the main README.md for detailed troubleshooting
