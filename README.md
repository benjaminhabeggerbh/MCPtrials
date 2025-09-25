# ⚠️ Disclaimer

> **This project is preparation work for a talk about MCP (Model Context Protocol) at a hackathon.**
>
> **Authorship & Development:**
> - 🤖 **Code written by:** Claude AI
> - 🎯 **Orchestrated through:** Cursor IDE
> - 👤 **Prompted and directed by:** Benjamin Habegger
>
> **Status:** This is a work in progress and does not claim to be complete or perfect. It represents a starting point for learning and experimenting with MCP servers, intended for educational and demonstration purposes.

---

# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- Cursor IDE (or another MCP-compatible client)

### Step 1: Install Dependencies
```bash
# Clone or download this project
cd MCPtrials

# Install required packages
pip install -r requirements.txt
```

### Step 1.5: One-Click Setup (Recommended for New Users)
For the quickest setup experience, run our automated setup script:

```bash
# Automatic setup - configures Cursor MCP integration
./setup_cursor_mcp.sh
```

**What this script does:**
- ✅ Finds your Cursor configuration directory automatically  
- ✅ Backs up any existing MCP configuration
- ✅ Adds the quote-server with the correct absolute path
- ✅ Merges with existing MCP servers (won't overwrite)
- ✅ Tests the server functionality (optional)

**After running the script:**
1. Restart Cursor IDE completely
2. Test by asking: *"What's the quote of the day?"*

**Skip to "Testing" below if you used the automatic setup!**


## 🤔 What is MCP and Why Do We Need It?

**Model Context Protocol (MCP)** is an open standard that enables AI assistants to securely connect to external tools, databases, and services. Think of it as a universal adapter that lets your AI assistant:

- 🔧 Use custom tools you build
- 📊 Access live data from APIs
- 💾 Connect to databases
- 🌐 Interact with web services
- 🔐 Do all this securely and consistently

**Why MCP matters:**
- **Standardized**: One protocol works across different AI assistants
- **Secure**: Built-in security and permission models
- **Extensible**: Easy to add new capabilities
- **Open**: Not locked to any specific vendor

This quote server demonstrates these concepts with a simple, fun example that provides access to a collection of funny, politically safe quotes.

## Features

- **Quote of the Day**: Get a consistent quote that remains the same throughout the day
- **Random Quotes**: Get random quotes from the collection
- **Category Filtering**: Filter quotes by category (programming, life, humor, etc.)
- **Statistics**: Get information about the quote collection
- **MCP Resources**: Access quotes through MCP resources

## 🏗️ MCP Architecture: The Three Components

Understanding MCP requires knowing its three main components:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   MCP CLIENT    │    │   MCP SERVER    │    │   ACTUAL TOOL   │
│  (Cursor/AI)    │◄──►│  (This Project) │◄──►│ (Quote Backend) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

1. **MCP Client** (Cursor, Claude, etc.): The AI assistant that wants to use tools
2. **MCP Server** (`mcp_quote_server.py`): Translates between MCP protocol and your tool
3. **Actual Tool** (`quotes_backend.py`): Your business logic/functionality

## Usage

### Step 2: Test the Server
```bash
# Test the quote backend directly
python quotes_backend.py

# Test the MCP server
python test_server.py
```

### Step 3: Integrate with Cursor

#### 🚀 **Quick Setup (Recommended)**
```bash
# Automatic setup - detects your system and configures Cursor
./setup_cursor_mcp.sh
```

This script automatically:
- Detects your OS and Cursor config location
- Backs up existing configuration  
- Adds the quote server with the correct path
- Tests the server (optional)

#### 📝 **Manual Setup (Alternative)**
1. **Find your Cursor MCP config file:**
   - **Linux/Mac**: `~/.cursor/mcp.json`  
   - **Windows**: `%APPDATA%\Cursor\mcp.json`

2. **Get your system-specific config:**
```bash
python get_portable_path.py
```

3. **Copy the generated config to your MCP file**

3. **Restart Cursor** and test:
   - Ask: *"What's the quote of the day?"*
   - Try: *"Give me a random programming quote"*
   - Check: *"What quote categories are available?"*

## 🎯 Integration Examples

### With Cursor IDE
Once configured, you can use natural language:
```
You: "Give me a motivational quote"
AI: Uses the MCP server to fetch a motivational quote
```

### With Other MCP Clients
The same server works with any MCP-compatible client by updating their configuration.

### Testing the Backend

To test the quotes backend directly:
```bash
python quotes_backend.py
```

## Available Tools

The MCP server exposes the following tools:

1. **get_random_quote**: Get a random quote, optionally filtered by category
   - Parameters: `category` (optional)

2. **get_quote_of_the_day**: Get today's featured quote (consistent throughout the day)
   - Parameters: none

3. **list_categories**: Get all available quote categories
   - Parameters: none

4. **get_stats**: Get statistics about the quote collection
   - Parameters: none

## Available Resources

The MCP server provides these resources:

- `quotes://daily`: Today's quote of the day
- `quotes://categories`: List of available categories
- `quotes://stats`: Collection statistics

## Quote Categories

The server includes quotes in the following categories:
- Programming
- Life
- Wisdom
- Motivation
- Work
- Humor
- Technology

## Configuration for MCP Clients

To use this server with an MCP client, add the following configuration:

```json
{
  "mcpServers": {
    "quote-server": {
      "command": "python",
      "args": ["/path/to/mcp_quote_server.py"],
      "env": {}
    }
  }
}
```

Replace `/path/to/mcp_quote_server.py` with the actual path to your server file.

## Example Usage

Once connected to an MCP client, you can:
- Ask for today's quote: "What's the quote of the day?"
- Get a random quote: "Give me a random quote"
- Get programming quotes: "Show me a programming quote"
- Check available categories: "What quote categories are available?"

## Development

The server is built using:
- **mcp**: Model Context Protocol library
- **Python 3.8+**: Core runtime
- **asyncio**: Async operations

## Quote Collection

The server includes 20 carefully curated quotes that are:
- Funny and entertaining
- Politically neutral
- Safe for all audiences
- Covering various topics from programming to life wisdom

## 🔧 Troubleshooting

### Common Issues

**❌ "Invalid config: mcpServers must be an object"**
- Check that your `mcp.json` has the correct structure with `mcpServers` as the root object
- Ensure JSON syntax is valid (use a JSON validator)

**❌ "Command not found" or "Permission denied"**  
- Use absolute paths in your MCP configuration
- Check that `python3` is available in your PATH
- On Windows, try `python` instead of `python3`

**❌ "Server not responding"**
- Test the server directly: `python run_server.py`
- Check console output for error messages
- Verify all dependencies are installed: `pip install -r requirements.txt`

**❌ "Tools not appearing in Cursor"**
- Restart Cursor completely after config changes
- Check the MCP config file location is correct
- Verify the absolute path in your config

### Debug Mode
Run the server with detailed logging:
```bash
python run_server.py 2> debug.log
```

## 🌐 Other Integrations

### Ollama Integration
To use with Ollama, you'll need an MCP-compatible wrapper. Popular options:
- **continue.dev**: VS Code extension that supports MCP
- **Open WebUI**: Web interface for Ollama with MCP support
- **Custom integration**: Build your own using Ollama's API

### What LLMs Need for MCP
For an LLM to successfully call tools via MCP, it needs:

1. **Tool Discovery**: Understanding what tools are available
2. **Schema Awareness**: Knowing the expected parameters and return types
3. **Context Management**: Maintaining conversation state across tool calls
4. **Error Handling**: Graceful handling of tool failures
5. **Security**: Respecting permissions and access controls

## 🎓 Next Steps & Learning

### Extend This Example
Try modifying this project:
- Add new quote categories
- Create weather, news, or calculator tools  
- Add database persistence
- Implement user preferences
- Add rate limiting or caching

### Build Your Own MCP Server
Key files to study:
- `mcp_quote_server.py`: Main MCP server implementation
- `quotes_backend.py`: Business logic separation
- `run_server.py`: Production runner with error handling

### Advanced Topics
- Authentication and authorization
- Resource management (files, URLs)
- Streaming responses
- Multiple transport types (stdio, HTTP, WebSocket)
- Error handling patterns

### Resources
- [MCP Specification](https://spec.modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Example Servers](https://github.com/modelcontextprotocol/servers)
- [Cursor MCP Docs](https://docs.cursor.com/context/mcp)

## 🤝 Contributing

This is a hackathon learning example! Feel free to:
- Add more quotes or categories
- Improve error handling
- Add tests
- Create additional example integrations
- Submit issues or improvements

## 🎯 Hackathon Presentation

This project includes a comprehensive LaTeX Beamer presentation (`mcp_presentation.tex`) covering:

- What is MCP and why we need it
- The 3 MCP components (Client, Server, Tool)
- Cursor IDE integration step-by-step
- Ollama integration options
- What LLMs need for tool calling
- Hands-on examples and next steps

### 🚀 Building the Presentation:

**Easy Way (Recommended):**
```bash
# Use the provided build script
./build_presentation.sh

# Get help on options
./build_presentation.sh --help

# Clean auxiliary files first, then build
./build_presentation.sh clean build
```

**Manual Way:**
```bash
# Compile the LaTeX manually
pdflatex mcp_presentation.tex
pdflatex mcp_presentation.tex  # Run twice for references
```

**Requirements:** LaTeX distribution (texlive-latex-base, texlive-latex-extra on Ubuntu/Debian)

The build script includes:
- ✅ Requirement checking (LaTeX installation)
- 🔧 Two-pass compilation for proper references
- 🧹 Automatic cleanup of auxiliary files
- 📖 Optional PDF opening
- 🎨 Colored output and progress indicators

## 📄 License

This project is open source and available for learning and modification.

---

**Happy hacking! 🚀**

*Questions? Check the troubleshooting section or ask in the hackathon Discord.*
