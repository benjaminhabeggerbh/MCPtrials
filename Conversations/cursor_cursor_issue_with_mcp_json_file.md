# Cursor issue with @mcp.json file
_Exported on 9/25/2025 at 11:27:40 GMT+2 from Cursor (1.5.11)_

---

**User**

cursor is unhappy with the @mcp.json file ...

---

**Cursor**

I can see that Cursor is showing an MCP configuration error: "Global MCP config: Invalid config: mcpServers must be an object". 

Looking at your current `mcp.json` file, it appears to contain server configuration data rather than the client-side MCP configuration that Cursor expects. Let me help you fix this.

```json
{
  "mcpServers": {
    "server-name": {
      "command": "python",
      "args": ["/path/to/server.py"],
      "env": {}
    }
  }
}
```

Now I understand the issue! The current `mcp.json` file contains server configuration data, but Cursor expects it to contain client configuration that tells Cursor how to connect to MCP servers.

The correct format should have an `mcpServers` object that specifies how to run your quote server. Let me fix this:

```jsonc
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/home/ben/Documents/HackerSpaceBielBienne/MCPtrials/run_server.py"],
      "env": {}
    }
  }
}

```

Perfect! I've fixed the MCP configuration issue. The problem was that your `mcp.json` file contained server configuration data, but Cursor expects it to contain client configuration that tells Cursor how to connect to MCP servers.

Here's what I changed:

**Before:** The file contained server metadata, quotes configuration, and logging settings.

**After:** The file now has the proper format that Cursor expects:
- `mcpServers` object containing server definitions
- `quote-server` configured to run using `python3` with the absolute path to your `run_server.py`
- Empty `env` object for environment variables

This should resolve the "mcpServers must be an object" error. The original server configuration data is still safe in your `config.json` file in the project directory, so nothing was lost.

The MCP server should now be properly configured for Cursor to use!

---

**User**

really cool, now cursor seems happy. so can you give me the quote of the day ?

---

**Cursor**

Absolutely! Now that Cursor is properly configured with your MCP quote server, let me get today's quote of the day for you:

Here's today's quote of the day:

**Quote of the Day**

*"The difference between genius and stupidity is that genius has its limits."*

— **Albert Einstein**

**Category:** wisdom  
**Date:** 2025-09-25  
**Quote ID:** 3482

Perfect! Your MCP quote server is now working beautifully with Cursor. The server is providing consistent daily quotes and everything is functioning as expected. 🎉

---

**User**

sweet. would you be so kind to document this microexample in a readme? We are preparing a hackthon from beginner level to experts all are welcome. so this first basic example should be documented for others to read and run themselves. 
Can you please also start a latex beamer project that gives me some slides for this. 
* What is MCP and why would we need it?
* the components of the actual tool to be called, the mcp server and the mcp client?
* How to integrate into curor?
* how to integrate into ollama?
* what does an llm need in order to actually call the tool via MCP?

---

**Cursor**

I'd be happy to help you document this MCP example for your hackathon! This is a great way to introduce people to MCP concepts from beginner to expert level.

```markdown
# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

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

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the MCP Server

To run the server directly:
```bash
python mcp_quote_server.py
```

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

```

```markdown
# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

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

## Usage

### Running the MCP Server

To run the server directly:
```bash
python mcp_quote_server.py
```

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

```

```markdown
# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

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

## Usage

### Step 2: Test the Server
```bash
# Test the quote backend directly
python quotes_backend.py

# Test the MCP server
python test_server.py
```

### Step 3: Integrate with Cursor

1. **Find your Cursor MCP config file:**
   - **Linux/Mac**: `~/.cursor/mcp.json`  
   - **Windows**: `%APPDATA%\Cursor\mcp.json`

2. **Create or update the config file:**
```json
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/ABSOLUTE/PATH/TO/MCPtrials/run_server.py"],
      "env": {}
    }
  }
}
```

⚠️ **Important**: Use the absolute path to `run_server.py` in your system!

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

```

```markdown
# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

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

## Usage

### Step 2: Test the Server
```bash
# Test the quote backend directly
python quotes_backend.py

# Test the MCP server
python test_server.py
```

### Step 3: Integrate with Cursor

1. **Find your Cursor MCP config file:**
   - **Linux/Mac**: `~/.cursor/mcp.json`  
   - **Windows**: `%APPDATA%\Cursor\mcp.json`

2. **Create or update the config file:**
```json
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/ABSOLUTE/PATH/TO/MCPtrials/run_server.py"],
      "env": {}
    }
  }
}
```

⚠️ **Important**: Use the absolute path to `run_server.py` in your system!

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

## 📄 License

This project is open source and available for learning and modification.

---

**Happy hacking! 🚀**

*Questions? Check the troubleshooting section or ask in the hackathon Discord.*

```

```latex
\documentclass[aspectratio=169]{beamer}

% Theme
\usetheme{Madrid}
\usecolortheme{default}

% Packages
\usepackage[utf8]{inputenc}
\usepackage[english]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage{fontawesome}

% Title page
\title[MCP Introduction]{Model Context Protocol (MCP)}
\subtitle{Connecting AI Assistants to Custom Tools}
\author{HackerSpace Biel/Bienne}
\institute{Hackathon Workshop}
\date{\today}

% Code style
\lstset{
    basicstyle=\ttfamily\footnotesize,
    backgroundcolor=\color{gray!10},
    frame=single,
    breaklines=true,
    keywordstyle=\color{blue},
    stringstyle=\color{red},
    commentstyle=\color{green!50!black},
    language=Python
}

% Custom commands
\newcommand{\mcp}{\textbf{MCP}}
\newcommand{\llm}{\textbf{LLM}}

\begin{document}

% Title slide
\begin{frame}
\titlepage
\end{frame}

% Outline
\begin{frame}{Outline}
\tableofcontents
\end{frame}

% Section 1: What is MCP?
\section{What is MCP and Why Do We Need It?}

\begin{frame}{The Problem: Isolated AI Assistants}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(ChatGPT, Claude)};
    
    % Barriers
    \draw[thick, red] (4,0) -- (4,2);
    \draw[thick, red] (5,0) -- (5,2);
    
    % External tools
    \draw[fill=green!20] (6,0.5) rectangle (8,1.5);
    \node at (7,1) {Database};
    
    \draw[fill=yellow!20] (9,0.5) rectangle (11,1.5);
    \node at (10,1) {API};
    
    \draw[fill=orange!20] (6,2.5) rectangle (8,3.5);
    \node at (7,3) {Files};
    
    \draw[fill=purple!20] (9,2.5) rectangle (11,3.5);
    \node at (10,3) {Tools};
    
    \node[red, font=\Large] at (4.5,4) {\textbf{ISOLATED}};
\end{tikzpicture}
\end{center}

\begin{itemize}
    \item AI assistants can't access your custom tools
    \item No standardized way to extend capabilities
    \item Each system has different integration methods
\end{itemize}
\end{frame}

\begin{frame}{The Solution: Model Context Protocol}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(Cursor, Claude)};
    
    % MCP Bridge
    \draw[fill=cyan!20] (4,0) rectangle (6,2);
    \node[align=center] at (5,1) {\textbf{MCP}\\Protocol};
    
    % External tools
    \draw[fill=green!20] (7,0.5) rectangle (9,1.5);
    \node at (8,1) {Database};
    
    \draw[fill=yellow!20] (10,0.5) rectangle (12,1.5);
    \node at (11,1) {API};
    
    \draw[fill=orange!20] (7,2.5) rectangle (9,3.5);
    \node at (8,3) {Files};
    
    \draw[fill=purple!20] (10,2.5) rectangle (12,3.5);
    \node at (11,3) {Tools};
    
    % Arrows
    \draw[thick, green, ->] (3,1) -- (4,1);
    \draw[thick, green, ->] (6,1) -- (7,1);
    \draw[thick, green, ->] (6,1.2) -- (10,1.2);
    \draw[thick, green, ->] (6,1.5) -- (7,3);
    \draw[thick, green, ->] (6,1.8) -- (10,3);
    
    \node[green, font=\Large] at (5,4) {\textbf{CONNECTED}};
\end{tikzpicture}
\end{center}

\textbf{Model Context Protocol (MCP)} is an open standard that enables AI assistants to securely connect to external tools and data sources.
\end{frame}

\begin{frame}{Why MCP Matters}
\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{For Developers:}
    \begin{itemize}
        \item \faCode\ Build once, use everywhere
        \item \faShield\ Built-in security model
        \item \faRocket\ Easy to implement
        \item \faCogs\ Standardized interface
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{For Users:}
    \begin{itemize}
        \item \faPlus\ Extend AI capabilities
        \item \faDatabase\ Access live data
        \item \faTools\ Use custom tools
        \item \faSync\ Consistent experience
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Real-world examples:}
\begin{itemize}
    \item "Check my database for recent orders"
    \item "Get weather from my local weather station"  
    \item "Run my custom analysis script"
    \item "Update my project management tool"
\end{itemize}
\end{frame}

% Section 2: MCP Components
\section{MCP Architecture: The Three Components}

\begin{frame}{MCP Components Overview}
\begin{center}
\begin{tikzpicture}[scale=0.9]
    % Client
    \draw[fill=blue!20, thick] (0,3) rectangle (3,5);
    \node[align=center] at (1.5,4) {\textbf{MCP Client}\\(Cursor, Claude)\\Wants to use tools};
    
    % Server
    \draw[fill=green!20, thick] (5,3) rectangle (8,5);
    \node[align=center] at (6.5,4) {\textbf{MCP Server}\\(Your Project)\\Protocol translator};
    
    % Tool
    \draw[fill=orange!20, thick] (10,3) rectangle (13,5);
    \node[align=center] at (11.5,4) {\textbf{Actual Tool}\\(Business Logic)\\Does the real work};
    
    % Arrows with labels
    \draw[thick, <->] (3,4) -- (5,4);
    \node[above] at (4,4.2) {MCP Protocol};
    
    \draw[thick, <->] (8,4) -- (10,4);
    \node[above] at (9,4.2) {Function Calls};
    
    % Descriptions
    \node[align=center] at (1.5,2) {\footnotesize Discovers tools\\Makes requests\\Shows results};
    \node[align=center] at (6.5,2) {\footnotesize Exposes tools\\Handles protocol\\Validates requests};
    \node[align=center] at (11.5,2) {\footnotesize Quote database\\Weather API\\File system};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{Component 1: MCP Client}
\textbf{The AI Assistant that wants to use your tools}

\begin{itemize}
    \item \textbf{Examples:} Cursor IDE, Claude Desktop, Custom apps
    \item \textbf{Responsibilities:}
    \begin{itemize}
        \item Discover available tools from servers
        \item Present tool capabilities to users
        \item Send tool requests via MCP protocol
        \item Display results to users
    \end{itemize}
    \item \textbf{User Experience:}
\end{itemize}

\begin{lstlisting}[language=bash]
User: "What's today's quote?"
Client: Discovers quote server has get_quote_of_the_day tool
Client: Calls tool via MCP
Client: Shows quote to user
\end{lstlisting}

\textbf{Key Point:} The client doesn't know about your business logic - it just knows how to call tools through MCP.
\end{frame}

\begin{frame}[fragile]{Component 2: MCP Server}
\textbf{The bridge between MCP protocol and your actual tools}

\begin{columns}
\begin{column}{0.6\textwidth}
\textbf{Responsibilities:}
\begin{itemize}
    \item Implement MCP protocol
    \item Expose tool schemas
    \item Handle tool requests
    \item Return structured responses
    \item Manage security/permissions
\end{itemize}
\end{column}
\begin{column}{0.4\textwidth}
\textbf{Our Example:}\\
\texttt{mcp\_quote\_server.py}
\begin{itemize}
    \item Exposes 4 tools
    \item Validates requests  
    \item Calls quote backend
    \item Returns formatted JSON
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def get_random_quote(category: str = None):
    # MCP Server translates request
    result = quotes_backend.get_random_quote(category)  
    # Calls actual tool
    return [TextContent(type="text", text=result)]
    # Returns MCP response
\end{lstlisting}
\end{frame}

\begin{frame}[fragile]{Component 3: Actual Tool}
\textbf{Your business logic that does the real work}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Characteristics:}
\begin{itemize}
    \item Contains your core logic
    \item Independent of MCP
    \item Can be used standalone
    \item Easier to test and maintain
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{Our Example:}\\
\texttt{quotes\_backend.py}
\begin{itemize}
    \item Stores 20 quotes
    \item Implements categories
    \item Generates daily quotes
    \item Returns formatted strings
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
class QuotesBackend:
    def get_random_quote(self, category=None):
        # Pure business logic
        quotes = self.quotes
        if category:
            quotes = [q for q in quotes if q['category'] == category]
        return random.choice(quotes)
\end{lstlisting}

\textbf{Key Point:} Separation of concerns makes your code cleaner and more maintainable.
\end{frame}

% Section 3: Integration with Cursor
\section{Integration with Cursor IDE}

\begin{frame}[fragile]{Cursor Integration Overview}
\textbf{Cursor} has built-in MCP support for extending AI capabilities.

\begin{center}
\begin{tikzpicture}[scale=0.8]
    % User
    \draw[fill=blue!10] (0,0) rectangle (2,1.5);
    \node at (1,0.75) {User};
    
    % Cursor
    \draw[fill=purple!20] (3,0) rectangle (6,1.5);
    \node at (4.5,0.75) {Cursor IDE};
    
    % MCP Config
    \draw[fill=yellow!20] (3,2) rectangle (6,3);
    \node at (4.5,2.5) {\texttt{mcp.json}};
    
    % Your Server
    \draw[fill=green!20] (8,0) rectangle (11,1.5);
    \node at (9.5,0.75) {Quote Server};
    
    % Arrows
    \draw[->] (2,0.75) -- (3,0.75);
    \draw[->] (4.5,2) -- (4.5,1.5);
    \draw[->] (6,0.75) -- (8,0.75);
    
    % Labels
    \node[above] at (2.5,0.9) {Chat};
    \node[right] at (6.2,2.2) {Configures};
    \node[above] at (7,0.9) {MCP};
\end{tikzpicture}
\end{center}

\textbf{Steps:}
\begin{enumerate}
    \item Create MCP configuration file
    \item Point to your server executable
    \item Restart Cursor
    \item Start using tools naturally in chat
\end{enumerate}
\end{frame}

\begin{frame}[fragile]{Step 1: Create MCP Configuration}
\textbf{Location:}
\begin{itemize}
    \item \textbf{Linux/Mac:} \texttt{\~{}/.cursor/mcp.json}
    \item \textbf{Windows:} \texttt{\%APPDATA\%\textbackslash Cursor\textbackslash mcp.json}
\end{itemize}

\textbf{Content:}
\begin{lstlisting}[language=json]
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/absolute/path/to/run_server.py"],
      "env": {}
    }
  }
}
\end{lstlisting}

\begin{alertblock}{Important}
\begin{itemize}
    \item Use \textbf{absolute paths} - relative paths won't work
    \item Check that \texttt{python3} is in your PATH
    \item On Windows, you may need \texttt{python} instead of \texttt{python3}
\end{itemize}
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Step 2: Test the Integration}
\textbf{Restart Cursor completely}, then try these commands:

\begin{lstlisting}[language=bash]
# Natural language requests:
"What's the quote of the day?"
"Give me a random programming quote"  
"Show me all available quote categories"
"Get statistics about the quote collection"
\end{lstlisting}

\begin{center}
\begin{tikzpicture}[scale=0.7]
    % Flow
    \node[draw, fill=blue!10] at (0,0) {User types request};
    \node[draw, fill=purple!10] at (0,-1.5) {Cursor processes with AI};
    \node[draw, fill=green!10] at (0,-3) {AI calls MCP tool};
    \node[draw, fill=yellow!10] at (0,-4.5) {Server returns result};
    \node[draw, fill=orange!10] at (0,-6) {Cursor shows response};
    
    % Arrows
    \draw[->] (0,-0.3) -- (0,-1.2);
    \draw[->] (0,-1.8) -- (0,-2.7);
    \draw[->] (0,-3.3) -- (0,-4.2);
    \draw[->] (0,-4.8) -- (0,-5.7);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Troubleshooting Cursor Integration}
\begin{block}{Common Issues}
\textbf{❌ "Invalid config: mcpServers must be an object"}
\begin{itemize}
    \item Check JSON syntax (use a validator)
    \item Ensure \texttt{mcpServers} is the root object
\end{itemize}

\textbf{❌ "Tools not appearing"}
\begin{itemize}
    \item Restart Cursor completely
    \item Check absolute paths in config
    \item Test server manually: \texttt{python run\_server.py}
\end{itemize}

\textbf{❌ "Permission denied"}
\begin{itemize}
    \item Verify Python is in PATH
    \item Check file permissions
    \item Try \texttt{python} instead of \texttt{python3} on Windows
\end{itemize}
\end{block}

\textbf{Debug tip:} Run server with logging: \texttt{python run\_server.py 2> debug.log}
\end{frame}

% Section 4: Integration with Ollama
\section{Integration with Ollama}

\begin{frame}{Ollama + MCP: Current State}
\begin{center}
\begin{tikzpicture}
    % Ollama
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{Ollama}\\Local LLM};
    
    % Question mark
    \node[font=\Huge, red] at (4.5,1) {?};
    
    % MCP
    \draw[fill=green!20] (6,0) rectangle (9,2);
    \node[align=center] at (7.5,1) {\textbf{MCP}\\Tools};
\end{tikzpicture}
\end{center}

\textbf{Current Status:}
\begin{itemize}
    \item Ollama doesn't have \textbf{direct} MCP support yet
    \item But you can connect them through intermediate tools!
\end{itemize}

\begin{alertblock}{Good News}
The MCP ecosystem is rapidly growing. Several projects are building MCP bridges for Ollama.
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Ollama Integration Options}
\textbf{Option 1: Continue.dev (VS Code Extension)}
\begin{lstlisting}[language=json]
// settings.json in VS Code
{
  "continue.mcp": {
    "servers": {
      "quote-server": {
        "command": "python3",
        "args": ["/path/to/run_server.py"]
      }
    }
  }
}
\end{lstlisting}

\textbf{Option 2: Open WebUI}
\begin{itemize}
    \item Web interface for Ollama
    \item Plugin system supports MCP
    \item Install MCP plugin and configure servers
\end{itemize}

\textbf{Option 3: Custom Bridge}
\begin{itemize}
    \item Use Ollama's API to create your own MCP client
    \item Connect Ollama responses to MCP tool calls
    \item More control but requires more development
\end{itemize}
\end{frame}

\begin{frame}[fragile]{Building a Simple Ollama Bridge}
\textbf{Basic concept for connecting Ollama to MCP:}

\begin{lstlisting}[language=Python]
import ollama
import subprocess
import json

def call_mcp_tool(tool_name, params):
    # Call your MCP server
    result = subprocess.run([
        "python3", "run_server.py", 
        "--tool", tool_name,
        "--params", json.dumps(params)
    ], capture_output=True, text=True)
    return result.stdout

def chat_with_tools(prompt):
    # Get response from Ollama
    response = ollama.chat(model='llama2', messages=[
        {'role': 'user', 'content': prompt}
    ])
    
    # Parse if tool call needed (requires custom logic)
    if "quote" in prompt.lower():
        quote = call_mcp_tool("get_random_quote", {})
        return f"{response['message']['content']}\n\nHere's a quote: {quote}"
    
    return response['message']['content']
\end{lstlisting}

\textbf{Note:} This is a simplified example. Real implementation needs proper tool detection and parsing.
\end{frame}

% Section 5: What LLMs Need for MCP
\section{What LLMs Need for MCP Tool Calling}

\begin{frame}{LLM Requirements for Tool Calling}
\textbf{For an LLM to successfully use MCP tools, it needs:}

\begin{enumerate}
    \item \textbf{Tool Discovery} - What tools are available?
    \item \textbf{Schema Awareness} - How to call each tool?
    \item \textbf{Context Management} - Remember conversation state
    \item \textbf{Error Handling} - Deal with failures gracefully
    \item \textbf{Security} - Respect permissions and limits
\end{enumerate}

\vspace{1em}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    \node[draw, circle, fill=blue!20] at (0,0) {LLM};
    \node[draw, fill=green!20] at (3,1) {Tool Schema};
    \node[draw, fill=yellow!20] at (3,0) {Tool Call};
    \node[draw, fill=orange!20] at (3,-1) {Result};
    
    \draw[->] (0.5,0.3) -- (2.5,0.8);
    \draw[->] (0.5,0) -- (2.5,0);
    \draw[->] (2.5,-0.8) -- (0.5,-0.3);
    
    \node[above right] at (1.2,0.5) {\footnotesize Discover};
    \node[above] at (1.5,0.2) {\footnotesize Execute};  
    \node[below] at (1.2,-0.5) {\footnotesize Process};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{1. Tool Discovery}
\textbf{The LLM needs to know what tools exist and what they do.}

MCP servers expose this through the \texttt{list\_tools} method:

\begin{lstlisting}[language=json]
{
  "tools": [
    {
      "name": "get_random_quote",
      "description": "Get a random quote, optionally filtered by category",
      "inputSchema": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string", 
            "description": "Quote category (optional)"
          }
        }
      }
    }
  ]
}
\end{lstlisting}

\textbf{The LLM uses this to understand:}
\begin{itemize}
    \item Tool name and purpose
    \item Required vs optional parameters  
    \item Parameter types and constraints
\end{itemize}
\end{frame}

\begin{frame}[fragile]{2. Schema Awareness}
\textbf{The LLM must call tools with correct parameters.}

\textbf{Example: User says "Give me a programming quote"}

\begin{lstlisting}[language=json]
// LLM analyzes request and generates:
{
  "name": "get_random_quote",
  "arguments": {
    "category": "programming"
  }
}
\end{lstlisting}

\textbf{Schema validation ensures:}
\begin{itemize}
    \item Parameter types are correct (\texttt{string}, not \texttt{int})
    \item Required parameters are provided
    \item Values are within acceptable ranges
    \item No extra/unknown parameters
\end{itemize}

\textbf{Bad Example:}
\begin{lstlisting}[language=json]
// This would fail validation:
{"name": "get_random_quote", "arguments": {"category": 123}}
\end{lstlisting}
\end{frame}

\begin{frame}{3. Context Management}
\textbf{LLMs need to maintain conversation state across tool calls.}

\textbf{Example conversation:}
\begin{enumerate}
    \item User: "Get me a quote about programming"
    \item LLM: Calls \texttt{get\_random\_quote(category="programming")}
    \item Server: Returns programming quote
    \item User: "Get another one from the same category"
    \item LLM: Remembers context, calls same tool with same category
\end{enumerate}

\vspace{1em}
\textbf{Context challenges:}
\begin{itemize}
    \item Remember previous tool calls and results
    \item Understand references like "same category", "that file", "the previous result"
    \item Chain tool calls when needed
    \item Maintain state across long conversations
\end{itemize}

\textbf{Advanced:} Some tools may return session IDs or state tokens that need to be preserved for subsequent calls.
\end{frame}

\begin{frame}[fragile]{4. Error Handling}
\textbf{Tools can fail - LLMs must handle errors gracefully.}

\textbf{Common error scenarios:}
\begin{lstlisting}[language=json]
// Tool not found
{"error": "Unknown tool: get_quote_by_id"}

// Invalid parameters  
{"error": "category 'invalid' not found"}

// Server error
{"error": "Quote database temporarily unavailable"}

// Permission denied
{"error": "User not authorized for premium quotes"}
\end{lstlisting}

\textbf{Good LLM error handling:}
\begin{itemize}
    \item Parse error messages and explain to user
    \item Suggest alternatives or corrections
    \item Retry with different parameters if appropriate
    \item Fall back to other tools or general knowledge
\end{itemize}

\textbf{Example:} "I couldn't find quotes in the 'sports' category. Available categories are: programming, life, wisdom, motivation, work, humor, technology."
\end{frame}

\begin{frame}{5. Security and Permissions}
\textbf{MCP includes built-in security features that LLMs must respect.}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Permission Types:}
\begin{itemize}
    \item Tool access rights
    \item Parameter restrictions  
    \item Rate limiting
    \item Resource quotas
    \item User authentication
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{LLM Responsibilities:}
\begin{itemize}
    \item Check permissions before calls
    \item Handle permission errors
    \item Respect rate limits
    \item Not expose sensitive info
    \item Ask for user consent
\end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Security Best Practices:}
\begin{itemize}
    \item Never expose API keys or credentials
    \item Validate all user inputs before tool calls  
    \item Implement proper authentication flows
    \item Log tool usage for audit purposes
    \item Use principle of least privilege
\end{itemize}
\end{frame}

% Section 6: Hands-on Demo
\section{Hands-on: Building Your First MCP Tool}

\begin{frame}[fragile]{Demo: Let's Build Together!}
\textbf{We'll extend our quote server with a new tool: \texttt{search\_quotes}}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def search_quotes(search_term: str):
    """Search for quotes containing specific text"""
    results = quotes_backend.search_quotes(search_term)
    return [TextContent(type="text", text=results)]
\end{lstlisting}

\textbf{Your turn to try:}
\begin{enumerate}
    \item Add the method to \texttt{quotes\_backend.py}
    \item Implement text search functionality
    \item Test with the MCP server
    \item Try it in Cursor: "Search for quotes about 'coding'"
\end{enumerate}

\vspace{1em}
\textbf{Challenge ideas:}
\begin{itemize}
    \item Add a weather tool
    \item Create a simple calculator
    \item Build a file search tool
    \item Make a note-taking system
\end{itemize}
\end{frame}

% Conclusion
\section{Wrap-up and Next Steps}

\begin{frame}{Key Takeaways}
\begin{center}
\Large\textbf{🎯 You now understand:}
\end{center}

\begin{itemize}
    \item \textbf{What MCP is:} A standard protocol for connecting AI to tools
    \item \textbf{The 3 components:} Client, Server, and Actual Tool  
    \item \textbf{Cursor integration:} Configure \texttt{mcp.json} and restart
    \item \textbf{Ollama options:} Use bridges and wrappers
    \item \textbf{LLM requirements:} Discovery, schema, context, errors, security
\end{itemize}

\vspace{1em}
\begin{center}
\begin{tikzpicture}
    \node[draw, fill=green!20, font=\Large] at (0,0) {\textbf{Ready to build!}};
    \draw[thick, green] (-2,-0.5) rectangle (2,0.5);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Next Steps for Hackathon}
\textbf{🚀 Ready to hack? Try these ideas:}

\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{Beginner Projects:}
    \begin{itemize}
        \item Extend the quote server
        \item Build a simple calculator
        \item Create a todo list tool
        \item Make a random joke generator
    \end{itemize}
    
    \textbf{Intermediate Projects:}
    \begin{itemize}
        \item Weather API integration
        \item File system navigator
        \item Database query tool
        \item Code snippet manager
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{Advanced Projects:}
    \begin{itemize}
        \item Multi-tool workflows
        \item Authentication systems
        \item Real-time data streams
        \item Custom Ollama bridge
    \end{itemize}
    
    \textbf{Resources:}
    \begin{itemize}
        \item \texttt{README.md} in project
        \item MCP specification docs
        \item Python SDK examples
        \item Community Discord
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\begin{center}
\textbf{Remember:} Start simple, iterate quickly, and have fun! 🎉
\end{center}
\end{frame}

\begin{frame}
\begin{center}
\Huge\textbf{Thank You!}

\vspace{2em}
\Large Questions \& Discussion

\vspace{2em}
\normalsize
\textbf{Resources:}\\
\texttt{github.com/your-repo/MCPtrials}\\
\texttt{docs.cursor.com/context/mcp}\\
\texttt{spec.modelcontextprotocol.io}

\vspace{1em}
\textbf{Happy Hacking! 🚀}
\end{center}
\end{frame}

\end{document}
```

Perfect! I've created both comprehensive documentation for your hackathon. Here's what you now have:

## 📚 Updated README.md
I've completely revamped your README with hackathon-friendly content including:
- **What is MCP and why it matters** - Perfect for beginners
- **Architecture explanation** - The 3-component model with clear diagrams  
- **Step-by-step setup guide** - From installation to Cursor integration
- **Troubleshooting section** - Common issues and solutions
- **Ollama integration options** - Different approaches explained
- **Next steps for learning** - Ideas for extending the project

## 🎯 LaTeX Beamer Presentation (`mcp_presentation.tex`)
A comprehensive presentation covering all your requested topics:

### Slides Include:
1. **What is MCP and Why We Need It?**
   - Problem: Isolated AI assistants
   - Solution: MCP as universal bridge
   - Real-world benefits and examples

2. **The 3 MCP Components**
   - MCP Client (Cursor, Claude, etc.)
   - MCP Server (your bridge code)  
   - Actual Tool (business logic)
   - Clear diagrams and code examples

3. **Cursor Integration**
   - Step-by-step configuration
   - `mcp.json` setup with examples
   - Testing and troubleshooting

4. **Ollama Integration**
   - Current state and options
   - Continue.dev, Open WebUI, custom bridges
   - Sample bridge code

5. **What LLMs Need for MCP**
   - Tool discovery and schema awareness
   - Context management across conversations
   - Error handling patterns
   - Security and permission models

6. **Hands-on Demo & Next Steps**
   - Live coding example
   - Project ideas from beginner to advanced
   - Resources for continued learning

## 🚀 To Use the Presentation:

```bash
# Compile the LaTeX
pdflatex mcp_presentation.tex
pdflatex mcp_presentation.tex  # Run twice for references

# Or use your preferred LaTeX editor (Overleaf, TeXworks, etc.)
```

The presentation is designed to be:
- **Beginner-friendly** but scales to expert level
- **Interactive** with live coding opportunities  
- **Practical** with real examples and troubleshooting
- **Visually clear** with diagrams and code snippets

Both documents work together perfectly - participants can follow along with the presentation and then dive deeper into the hands-on README for implementation details. This should give your hackathon attendees everything they need to understand and build their first MCP tools! 🎉

```shellscript
# Compile the LaTeX
pdflatex mcp_presentation.tex
pdflatex mcp_presentation.tex  # Run twice for references

# Or use your preferred LaTeX editor (Overleaf, TeXworks, etc.)
```

---

**User**

please also make a shellscript that i can use to build the pdf

---

**Cursor**

```shellscript
#!/bin/bash

# Build script for MCP presentation
# Usage: ./build_presentation.sh [clean]

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
TEX_FILE="mcp_presentation.tex"
PDF_FILE="mcp_presentation.pdf"
LOG_FILE="mcp_presentation.log"

echo -e "${BLUE}🎯 MCP Presentation Build Script${NC}"
echo "=================================="

# Function to clean auxiliary files
clean_aux_files() {
    echo -e "${YELLOW}🧹 Cleaning auxiliary files...${NC}"
    rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz
    echo -e "${GREEN}✅ Auxiliary files cleaned${NC}"
}

# Function to check requirements
check_requirements() {
    echo -e "${BLUE}🔍 Checking requirements...${NC}"
    
    if ! command -v pdflatex &> /dev/null; then
        echo -e "${RED}❌ Error: pdflatex not found!${NC}"
        echo "Please install LaTeX (e.g., texlive-latex-base, texlive-latex-extra)"
        echo "Ubuntu/Debian: sudo apt-get install texlive-latex-base texlive-latex-extra"
        echo "macOS: brew install mactex"
        exit 1
    fi
    
    if [ ! -f "$TEX_FILE" ]; then
        echo -e "${RED}❌ Error: $TEX_FILE not found!${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Requirements check passed${NC}"
}

# Function to build PDF
build_pdf() {
    echo -e "${BLUE}🔨 Building PDF presentation...${NC}"
    echo "Input file: $TEX_FILE"
    echo "Output file: $PDF_FILE"
    echo ""
    
    # First pass
    echo -e "${YELLOW}📝 Running pdflatex (first pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ First pass completed${NC}"
    else
        echo -e "${RED}❌ First pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Second pass (for references, table of contents, etc.)
    echo -e "${YELLOW}📝 Running pdflatex (second pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Second pass completed${NC}"
    else
        echo -e "${RED}❌ Second pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Check if PDF was created
    if [ -f "$PDF_FILE" ]; then
        FILE_SIZE=$(du -h "$PDF_FILE" | cut -f1)
        echo -e "${GREEN}🎉 SUCCESS! PDF created: $PDF_FILE ($FILE_SIZE)${NC}"
    else
        echo -e "${RED}❌ Error: PDF file not created${NC}"
        exit 1
    fi
}

# Function to open PDF (optional)
open_pdf() {
    echo ""
    read -p "Would you like to open the PDF? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${BLUE}📖 Opening PDF...${NC}"
        
        # Try different PDF viewers
        if command -v xdg-open &> /dev/null; then
            xdg-open "$PDF_FILE" &
        elif command -v open &> /dev/null; then  # macOS
            open "$PDF_FILE" &
        elif command -v evince &> /dev/null; then
            evince "$PDF_FILE" &
        elif command -v okular &> /dev/null; then
            okular "$PDF_FILE" &
        else
            echo -e "${YELLOW}⚠️  Could not find a PDF viewer. Please open $PDF_FILE manually.${NC}"
        fi
    fi
}

# Main script logic
main() {
    # Handle command line arguments
    if [ "$1" = "clean" ]; then
        clean_aux_files
        if [ "$2" != "build" ]; then
            exit 0
        fi
    fi
    
    # Build process
    check_requirements
    build_pdf
    
    # Optional cleanup
    echo ""
    read -p "Clean up auxiliary files? (Y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        clean_aux_files
    fi
    
    # Optional PDF opening
    open_pdf
    
    echo ""
    echo -e "${GREEN}🚀 All done! Your presentation is ready for the hackathon!${NC}"
    echo -e "📁 File: $(pwd)/$PDF_FILE"
}

# Handle script interruption
trap 'echo -e "\n${YELLOW}⚠️  Build interrupted${NC}"; exit 1' INT TERM

# Run main function
main "$@"
```

```latex
\documentclass[aspectratio=169]{beamer}

% Theme
\usetheme{Madrid}
\usecolortheme{default}

% Packages
\usepackage[utf8]{inputenc}
\usepackage[english]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{tikz}
% \usepackage{fontawesome} % Commented out - not available on all systems

% Title page
\title[MCP Introduction]{Model Context Protocol (MCP)}
\subtitle{Connecting AI Assistants to Custom Tools}
\author{HackerSpace Biel/Bienne}
\institute{Hackathon Workshop}
\date{\today}

% Code style
\lstset{
    basicstyle=\ttfamily\footnotesize,
    backgroundcolor=\color{gray!10},
    frame=single,
    breaklines=true,
    keywordstyle=\color{blue},
    stringstyle=\color{red},
    commentstyle=\color{green!50!black},
    language=Python
}

% Custom commands
\newcommand{\mcp}{\textbf{MCP}}
\newcommand{\llm}{\textbf{LLM}}

\begin{document}

% Title slide
\begin{frame}
\titlepage
\end{frame}

% Outline
\begin{frame}{Outline}
\tableofcontents
\end{frame}

% Section 1: What is MCP?
\section{What is MCP and Why Do We Need It?}

\begin{frame}{The Problem: Isolated AI Assistants}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(ChatGPT, Claude)};
    
    % Barriers
    \draw[thick, red] (4,0) -- (4,2);
    \draw[thick, red] (5,0) -- (5,2);
    
    % External tools
    \draw[fill=green!20] (6,0.5) rectangle (8,1.5);
    \node at (7,1) {Database};
    
    \draw[fill=yellow!20] (9,0.5) rectangle (11,1.5);
    \node at (10,1) {API};
    
    \draw[fill=orange!20] (6,2.5) rectangle (8,3.5);
    \node at (7,3) {Files};
    
    \draw[fill=purple!20] (9,2.5) rectangle (11,3.5);
    \node at (10,3) {Tools};
    
    \node[red, font=\Large] at (4.5,4) {\textbf{ISOLATED}};
\end{tikzpicture}
\end{center}

\begin{itemize}
    \item AI assistants can't access your custom tools
    \item No standardized way to extend capabilities
    \item Each system has different integration methods
\end{itemize}
\end{frame}

\begin{frame}{The Solution: Model Context Protocol}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(Cursor, Claude)};
    
    % MCP Bridge
    \draw[fill=cyan!20] (4,0) rectangle (6,2);
    \node[align=center] at (5,1) {\textbf{MCP}\\Protocol};
    
    % External tools
    \draw[fill=green!20] (7,0.5) rectangle (9,1.5);
    \node at (8,1) {Database};
    
    \draw[fill=yellow!20] (10,0.5) rectangle (12,1.5);
    \node at (11,1) {API};
    
    \draw[fill=orange!20] (7,2.5) rectangle (9,3.5);
    \node at (8,3) {Files};
    
    \draw[fill=purple!20] (10,2.5) rectangle (12,3.5);
    \node at (11,3) {Tools};
    
    % Arrows
    \draw[thick, green, ->] (3,1) -- (4,1);
    \draw[thick, green, ->] (6,1) -- (7,1);
    \draw[thick, green, ->] (6,1.2) -- (10,1.2);
    \draw[thick, green, ->] (6,1.5) -- (7,3);
    \draw[thick, green, ->] (6,1.8) -- (10,3);
    
    \node[green, font=\Large] at (5,4) {\textbf{CONNECTED}};
\end{tikzpicture}
\end{center}

\textbf{Model Context Protocol (MCP)} is an open standard that enables AI assistants to securely connect to external tools and data sources.
\end{frame}

\begin{frame}{Why MCP Matters}
\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{For Developers:}
    \begin{itemize}
        \item \faCode\ Build once, use everywhere
        \item \faShield\ Built-in security model
        \item \faRocket\ Easy to implement
        \item \faCogs\ Standardized interface
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{For Users:}
    \begin{itemize}
        \item \faPlus\ Extend AI capabilities
        \item \faDatabase\ Access live data
        \item \faTools\ Use custom tools
        \item \faSync\ Consistent experience
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Real-world examples:}
\begin{itemize}
    \item "Check my database for recent orders"
    \item "Get weather from my local weather station"  
    \item "Run my custom analysis script"
    \item "Update my project management tool"
\end{itemize}
\end{frame}

% Section 2: MCP Components
\section{MCP Architecture: The Three Components}

\begin{frame}{MCP Components Overview}
\begin{center}
\begin{tikzpicture}[scale=0.9]
    % Client
    \draw[fill=blue!20, thick] (0,3) rectangle (3,5);
    \node[align=center] at (1.5,4) {\textbf{MCP Client}\\(Cursor, Claude)\\Wants to use tools};
    
    % Server
    \draw[fill=green!20, thick] (5,3) rectangle (8,5);
    \node[align=center] at (6.5,4) {\textbf{MCP Server}\\(Your Project)\\Protocol translator};
    
    % Tool
    \draw[fill=orange!20, thick] (10,3) rectangle (13,5);
    \node[align=center] at (11.5,4) {\textbf{Actual Tool}\\(Business Logic)\\Does the real work};
    
    % Arrows with labels
    \draw[thick, <->] (3,4) -- (5,4);
    \node[above] at (4,4.2) {MCP Protocol};
    
    \draw[thick, <->] (8,4) -- (10,4);
    \node[above] at (9,4.2) {Function Calls};
    
    % Descriptions
    \node[align=center] at (1.5,2) {\footnotesize Discovers tools\\Makes requests\\Shows results};
    \node[align=center] at (6.5,2) {\footnotesize Exposes tools\\Handles protocol\\Validates requests};
    \node[align=center] at (11.5,2) {\footnotesize Quote database\\Weather API\\File system};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{Component 1: MCP Client}
\textbf{The AI Assistant that wants to use your tools}

\begin{itemize}
    \item \textbf{Examples:} Cursor IDE, Claude Desktop, Custom apps
    \item \textbf{Responsibilities:}
    \begin{itemize}
        \item Discover available tools from servers
        \item Present tool capabilities to users
        \item Send tool requests via MCP protocol
        \item Display results to users
    \end{itemize}
    \item \textbf{User Experience:}
\end{itemize}

\begin{lstlisting}[language=bash]
User: "What's today's quote?"
Client: Discovers quote server has get_quote_of_the_day tool
Client: Calls tool via MCP
Client: Shows quote to user
\end{lstlisting}

\textbf{Key Point:} The client doesn't know about your business logic - it just knows how to call tools through MCP.
\end{frame}

\begin{frame}[fragile]{Component 2: MCP Server}
\textbf{The bridge between MCP protocol and your actual tools}

\begin{columns}
\begin{column}{0.6\textwidth}
\textbf{Responsibilities:}
\begin{itemize}
    \item Implement MCP protocol
    \item Expose tool schemas
    \item Handle tool requests
    \item Return structured responses
    \item Manage security/permissions
\end{itemize}
\end{column}
\begin{column}{0.4\textwidth}
\textbf{Our Example:}\\
\texttt{mcp\_quote\_server.py}
\begin{itemize}
    \item Exposes 4 tools
    \item Validates requests  
    \item Calls quote backend
    \item Returns formatted JSON
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def get_random_quote(category: str = None):
    # MCP Server translates request
    result = quotes_backend.get_random_quote(category)  
    # Calls actual tool
    return [TextContent(type="text", text=result)]
    # Returns MCP response
\end{lstlisting}
\end{frame}

\begin{frame}[fragile]{Component 3: Actual Tool}
\textbf{Your business logic that does the real work}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Characteristics:}
\begin{itemize}
    \item Contains your core logic
    \item Independent of MCP
    \item Can be used standalone
    \item Easier to test and maintain
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{Our Example:}\\
\texttt{quotes\_backend.py}
\begin{itemize}
    \item Stores 20 quotes
    \item Implements categories
    \item Generates daily quotes
    \item Returns formatted strings
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
class QuotesBackend:
    def get_random_quote(self, category=None):
        # Pure business logic
        quotes = self.quotes
        if category:
            quotes = [q for q in quotes if q['category'] == category]
        return random.choice(quotes)
\end{lstlisting}

\textbf{Key Point:} Separation of concerns makes your code cleaner and more maintainable.
\end{frame}

% Section 3: Integration with Cursor
\section{Integration with Cursor IDE}

\begin{frame}[fragile]{Cursor Integration Overview}
\textbf{Cursor} has built-in MCP support for extending AI capabilities.

\begin{center}
\begin{tikzpicture}[scale=0.8]
    % User
    \draw[fill=blue!10] (0,0) rectangle (2,1.5);
    \node at (1,0.75) {User};
    
    % Cursor
    \draw[fill=purple!20] (3,0) rectangle (6,1.5);
    \node at (4.5,0.75) {Cursor IDE};
    
    % MCP Config
    \draw[fill=yellow!20] (3,2) rectangle (6,3);
    \node at (4.5,2.5) {\texttt{mcp.json}};
    
    % Your Server
    \draw[fill=green!20] (8,0) rectangle (11,1.5);
    \node at (9.5,0.75) {Quote Server};
    
    % Arrows
    \draw[->] (2,0.75) -- (3,0.75);
    \draw[->] (4.5,2) -- (4.5,1.5);
    \draw[->] (6,0.75) -- (8,0.75);
    
    % Labels
    \node[above] at (2.5,0.9) {Chat};
    \node[right] at (6.2,2.2) {Configures};
    \node[above] at (7,0.9) {MCP};
\end{tikzpicture}
\end{center}

\textbf{Steps:}
\begin{enumerate}
    \item Create MCP configuration file
    \item Point to your server executable
    \item Restart Cursor
    \item Start using tools naturally in chat
\end{enumerate}
\end{frame}

\begin{frame}[fragile]{Step 1: Create MCP Configuration}
\textbf{Location:}
\begin{itemize}
    \item \textbf{Linux/Mac:} \texttt{\~{}/.cursor/mcp.json}
    \item \textbf{Windows:} \texttt{\%APPDATA\%\textbackslash Cursor\textbackslash mcp.json}
\end{itemize}

\textbf{Content:}
\begin{lstlisting}[language=json]
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/absolute/path/to/run_server.py"],
      "env": {}
    }
  }
}
\end{lstlisting}

\begin{alertblock}{Important}
\begin{itemize}
    \item Use \textbf{absolute paths} - relative paths won't work
    \item Check that \texttt{python3} is in your PATH
    \item On Windows, you may need \texttt{python} instead of \texttt{python3}
\end{itemize}
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Step 2: Test the Integration}
\textbf{Restart Cursor completely}, then try these commands:

\begin{lstlisting}[language=bash]
# Natural language requests:
"What's the quote of the day?"
"Give me a random programming quote"  
"Show me all available quote categories"
"Get statistics about the quote collection"
\end{lstlisting}

\begin{center}
\begin{tikzpicture}[scale=0.7]
    % Flow
    \node[draw, fill=blue!10] at (0,0) {User types request};
    \node[draw, fill=purple!10] at (0,-1.5) {Cursor processes with AI};
    \node[draw, fill=green!10] at (0,-3) {AI calls MCP tool};
    \node[draw, fill=yellow!10] at (0,-4.5) {Server returns result};
    \node[draw, fill=orange!10] at (0,-6) {Cursor shows response};
    
    % Arrows
    \draw[->] (0,-0.3) -- (0,-1.2);
    \draw[->] (0,-1.8) -- (0,-2.7);
    \draw[->] (0,-3.3) -- (0,-4.2);
    \draw[->] (0,-4.8) -- (0,-5.7);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Troubleshooting Cursor Integration}
\begin{block}{Common Issues}
\textbf{❌ "Invalid config: mcpServers must be an object"}
\begin{itemize}
    \item Check JSON syntax (use a validator)
    \item Ensure \texttt{mcpServers} is the root object
\end{itemize}

\textbf{❌ "Tools not appearing"}
\begin{itemize}
    \item Restart Cursor completely
    \item Check absolute paths in config
    \item Test server manually: \texttt{python run\_server.py}
\end{itemize}

\textbf{❌ "Permission denied"}
\begin{itemize}
    \item Verify Python is in PATH
    \item Check file permissions
    \item Try \texttt{python} instead of \texttt{python3} on Windows
\end{itemize}
\end{block}

\textbf{Debug tip:} Run server with logging: \texttt{python run\_server.py 2> debug.log}
\end{frame}

% Section 4: Integration with Ollama
\section{Integration with Ollama}

\begin{frame}{Ollama + MCP: Current State}
\begin{center}
\begin{tikzpicture}
    % Ollama
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{Ollama}\\Local LLM};
    
    % Question mark
    \node[font=\Huge, red] at (4.5,1) {?};
    
    % MCP
    \draw[fill=green!20] (6,0) rectangle (9,2);
    \node[align=center] at (7.5,1) {\textbf{MCP}\\Tools};
\end{tikzpicture}
\end{center}

\textbf{Current Status:}
\begin{itemize}
    \item Ollama doesn't have \textbf{direct} MCP support yet
    \item But you can connect them through intermediate tools!
\end{itemize}

\begin{alertblock}{Good News}
The MCP ecosystem is rapidly growing. Several projects are building MCP bridges for Ollama.
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Ollama Integration Options}
\textbf{Option 1: Continue.dev (VS Code Extension)}
\begin{lstlisting}[language=json]
// settings.json in VS Code
{
  "continue.mcp": {
    "servers": {
      "quote-server": {
        "command": "python3",
        "args": ["/path/to/run_server.py"]
      }
    }
  }
}
\end{lstlisting}

\textbf{Option 2: Open WebUI}
\begin{itemize}
    \item Web interface for Ollama
    \item Plugin system supports MCP
    \item Install MCP plugin and configure servers
\end{itemize}

\textbf{Option 3: Custom Bridge}
\begin{itemize}
    \item Use Ollama's API to create your own MCP client
    \item Connect Ollama responses to MCP tool calls
    \item More control but requires more development
\end{itemize}
\end{frame}

\begin{frame}[fragile]{Building a Simple Ollama Bridge}
\textbf{Basic concept for connecting Ollama to MCP:}

\begin{lstlisting}[language=Python]
import ollama
import subprocess
import json

def call_mcp_tool(tool_name, params):
    # Call your MCP server
    result = subprocess.run([
        "python3", "run_server.py", 
        "--tool", tool_name,
        "--params", json.dumps(params)
    ], capture_output=True, text=True)
    return result.stdout

def chat_with_tools(prompt):
    # Get response from Ollama
    response = ollama.chat(model='llama2', messages=[
        {'role': 'user', 'content': prompt}
    ])
    
    # Parse if tool call needed (requires custom logic)
    if "quote" in prompt.lower():
        quote = call_mcp_tool("get_random_quote", {})
        return f"{response['message']['content']}\n\nHere's a quote: {quote}"
    
    return response['message']['content']
\end{lstlisting}

\textbf{Note:} This is a simplified example. Real implementation needs proper tool detection and parsing.
\end{frame}

% Section 5: What LLMs Need for MCP
\section{What LLMs Need for MCP Tool Calling}

\begin{frame}{LLM Requirements for Tool Calling}
\textbf{For an LLM to successfully use MCP tools, it needs:}

\begin{enumerate}
    \item \textbf{Tool Discovery} - What tools are available?
    \item \textbf{Schema Awareness} - How to call each tool?
    \item \textbf{Context Management} - Remember conversation state
    \item \textbf{Error Handling} - Deal with failures gracefully
    \item \textbf{Security} - Respect permissions and limits
\end{enumerate}

\vspace{1em}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    \node[draw, circle, fill=blue!20] at (0,0) {LLM};
    \node[draw, fill=green!20] at (3,1) {Tool Schema};
    \node[draw, fill=yellow!20] at (3,0) {Tool Call};
    \node[draw, fill=orange!20] at (3,-1) {Result};
    
    \draw[->] (0.5,0.3) -- (2.5,0.8);
    \draw[->] (0.5,0) -- (2.5,0);
    \draw[->] (2.5,-0.8) -- (0.5,-0.3);
    
    \node[above right] at (1.2,0.5) {\footnotesize Discover};
    \node[above] at (1.5,0.2) {\footnotesize Execute};  
    \node[below] at (1.2,-0.5) {\footnotesize Process};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{1. Tool Discovery}
\textbf{The LLM needs to know what tools exist and what they do.}

MCP servers expose this through the \texttt{list\_tools} method:

\begin{lstlisting}[language=json]
{
  "tools": [
    {
      "name": "get_random_quote",
      "description": "Get a random quote, optionally filtered by category",
      "inputSchema": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string", 
            "description": "Quote category (optional)"
          }
        }
      }
    }
  ]
}
\end{lstlisting}

\textbf{The LLM uses this to understand:}
\begin{itemize}
    \item Tool name and purpose
    \item Required vs optional parameters  
    \item Parameter types and constraints
\end{itemize}
\end{frame}

\begin{frame}[fragile]{2. Schema Awareness}
\textbf{The LLM must call tools with correct parameters.}

\textbf{Example: User says "Give me a programming quote"}

\begin{lstlisting}[language=json]
// LLM analyzes request and generates:
{
  "name": "get_random_quote",
  "arguments": {
    "category": "programming"
  }
}
\end{lstlisting}

\textbf{Schema validation ensures:}
\begin{itemize}
    \item Parameter types are correct (\texttt{string}, not \texttt{int})
    \item Required parameters are provided
    \item Values are within acceptable ranges
    \item No extra/unknown parameters
\end{itemize}

\textbf{Bad Example:}
\begin{lstlisting}[language=json]
// This would fail validation:
{"name": "get_random_quote", "arguments": {"category": 123}}
\end{lstlisting}
\end{frame}

\begin{frame}{3. Context Management}
\textbf{LLMs need to maintain conversation state across tool calls.}

\textbf{Example conversation:}
\begin{enumerate}
    \item User: "Get me a quote about programming"
    \item LLM: Calls \texttt{get\_random\_quote(category="programming")}
    \item Server: Returns programming quote
    \item User: "Get another one from the same category"
    \item LLM: Remembers context, calls same tool with same category
\end{enumerate}

\vspace{1em}
\textbf{Context challenges:}
\begin{itemize}
    \item Remember previous tool calls and results
    \item Understand references like "same category", "that file", "the previous result"
    \item Chain tool calls when needed
    \item Maintain state across long conversations
\end{itemize}

\textbf{Advanced:} Some tools may return session IDs or state tokens that need to be preserved for subsequent calls.
\end{frame}

\begin{frame}[fragile]{4. Error Handling}
\textbf{Tools can fail - LLMs must handle errors gracefully.}

\textbf{Common error scenarios:}
\begin{lstlisting}[language=json]
// Tool not found
{"error": "Unknown tool: get_quote_by_id"}

// Invalid parameters  
{"error": "category 'invalid' not found"}

// Server error
{"error": "Quote database temporarily unavailable"}

// Permission denied
{"error": "User not authorized for premium quotes"}
\end{lstlisting}

\textbf{Good LLM error handling:}
\begin{itemize}
    \item Parse error messages and explain to user
    \item Suggest alternatives or corrections
    \item Retry with different parameters if appropriate
    \item Fall back to other tools or general knowledge
\end{itemize}

\textbf{Example:} "I couldn't find quotes in the 'sports' category. Available categories are: programming, life, wisdom, motivation, work, humor, technology."
\end{frame}

\begin{frame}{5. Security and Permissions}
\textbf{MCP includes built-in security features that LLMs must respect.}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Permission Types:}
\begin{itemize}
    \item Tool access rights
    \item Parameter restrictions  
    \item Rate limiting
    \item Resource quotas
    \item User authentication
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{LLM Responsibilities:}
\begin{itemize}
    \item Check permissions before calls
    \item Handle permission errors
    \item Respect rate limits
    \item Not expose sensitive info
    \item Ask for user consent
\end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Security Best Practices:}
\begin{itemize}
    \item Never expose API keys or credentials
    \item Validate all user inputs before tool calls  
    \item Implement proper authentication flows
    \item Log tool usage for audit purposes
    \item Use principle of least privilege
\end{itemize}
\end{frame}

% Section 6: Hands-on Demo
\section{Hands-on: Building Your First MCP Tool}

\begin{frame}[fragile]{Demo: Let's Build Together!}
\textbf{We'll extend our quote server with a new tool: \texttt{search\_quotes}}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def search_quotes(search_term: str):
    """Search for quotes containing specific text"""
    results = quotes_backend.search_quotes(search_term)
    return [TextContent(type="text", text=results)]
\end{lstlisting}

\textbf{Your turn to try:}
\begin{enumerate}
    \item Add the method to \texttt{quotes\_backend.py}
    \item Implement text search functionality
    \item Test with the MCP server
    \item Try it in Cursor: "Search for quotes about 'coding'"
\end{enumerate}

\vspace{1em}
\textbf{Challenge ideas:}
\begin{itemize}
    \item Add a weather tool
    \item Create a simple calculator
    \item Build a file search tool
    \item Make a note-taking system
\end{itemize}
\end{frame}

% Conclusion
\section{Wrap-up and Next Steps}

\begin{frame}{Key Takeaways}
\begin{center}
\Large\textbf{🎯 You now understand:}
\end{center}

\begin{itemize}
    \item \textbf{What MCP is:} A standard protocol for connecting AI to tools
    \item \textbf{The 3 components:} Client, Server, and Actual Tool  
    \item \textbf{Cursor integration:} Configure \texttt{mcp.json} and restart
    \item \textbf{Ollama options:} Use bridges and wrappers
    \item \textbf{LLM requirements:} Discovery, schema, context, errors, security
\end{itemize}

\vspace{1em}
\begin{center}
\begin{tikzpicture}
    \node[draw, fill=green!20, font=\Large] at (0,0) {\textbf{Ready to build!}};
    \draw[thick, green] (-2,-0.5) rectangle (2,0.5);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Next Steps for Hackathon}
\textbf{🚀 Ready to hack? Try these ideas:}

\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{Beginner Projects:}
    \begin{itemize}
        \item Extend the quote server
        \item Build a simple calculator
        \item Create a todo list tool
        \item Make a random joke generator
    \end{itemize}
    
    \textbf{Intermediate Projects:}
    \begin{itemize}
        \item Weather API integration
        \item File system navigator
        \item Database query tool
        \item Code snippet manager
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{Advanced Projects:}
    \begin{itemize}
        \item Multi-tool workflows
        \item Authentication systems
        \item Real-time data streams
        \item Custom Ollama bridge
    \end{itemize}
    
    \textbf{Resources:}
    \begin{itemize}
        \item \texttt{README.md} in project
        \item MCP specification docs
        \item Python SDK examples
        \item Community Discord
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\begin{center}
\textbf{Remember:} Start simple, iterate quickly, and have fun! 🎉
\end{center}
\end{frame}

\begin{frame}
\begin{center}
\Huge\textbf{Thank You!}

\vspace{2em}
\Large Questions \& Discussion

\vspace{2em}
\normalsize
\textbf{Resources:}\\
\texttt{github.com/your-repo/MCPtrials}\\
\texttt{docs.cursor.com/context/mcp}\\
\texttt{spec.modelcontextprotocol.io}

\vspace{1em}
\textbf{Happy Hacking! 🚀}
\end{center}
\end{frame}

\end{document}

```

```latex
\documentclass[aspectratio=169]{beamer}

% Theme
\usetheme{Madrid}
\usecolortheme{default}

% Packages
\usepackage[utf8]{inputenc}
\usepackage[english]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{tikz}
% \usepackage{fontawesome} % Commented out - not available on all systems

% Title page
\title[MCP Introduction]{Model Context Protocol (MCP)}
\subtitle{Connecting AI Assistants to Custom Tools}
\author{HackerSpace Biel/Bienne}
\institute{Hackathon Workshop}
\date{\today}

% Code style
\lstset{
    basicstyle=\ttfamily\footnotesize,
    backgroundcolor=\color{gray!10},
    frame=single,
    breaklines=true,
    keywordstyle=\color{blue},
    stringstyle=\color{red},
    commentstyle=\color{green!50!black},
    language=Python
}

% Custom commands
\newcommand{\mcp}{\textbf{MCP}}
\newcommand{\llm}{\textbf{LLM}}

\begin{document}

% Title slide
\begin{frame}
\titlepage
\end{frame}

% Outline
\begin{frame}{Outline}
\tableofcontents
\end{frame}

% Section 1: What is MCP?
\section{What is MCP and Why Do We Need It?}

\begin{frame}{The Problem: Isolated AI Assistants}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(ChatGPT, Claude)};
    
    % Barriers
    \draw[thick, red] (4,0) -- (4,2);
    \draw[thick, red] (5,0) -- (5,2);
    
    % External tools
    \draw[fill=green!20] (6,0.5) rectangle (8,1.5);
    \node at (7,1) {Database};
    
    \draw[fill=yellow!20] (9,0.5) rectangle (11,1.5);
    \node at (10,1) {API};
    
    \draw[fill=orange!20] (6,2.5) rectangle (8,3.5);
    \node at (7,3) {Files};
    
    \draw[fill=purple!20] (9,2.5) rectangle (11,3.5);
    \node at (10,3) {Tools};
    
    \node[red, font=\Large] at (4.5,4) {\textbf{ISOLATED}};
\end{tikzpicture}
\end{center}

\begin{itemize}
    \item AI assistants can't access your custom tools
    \item No standardized way to extend capabilities
    \item Each system has different integration methods
\end{itemize}
\end{frame}

\begin{frame}{The Solution: Model Context Protocol}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(Cursor, Claude)};
    
    % MCP Bridge
    \draw[fill=cyan!20] (4,0) rectangle (6,2);
    \node[align=center] at (5,1) {\textbf{MCP}\\Protocol};
    
    % External tools
    \draw[fill=green!20] (7,0.5) rectangle (9,1.5);
    \node at (8,1) {Database};
    
    \draw[fill=yellow!20] (10,0.5) rectangle (12,1.5);
    \node at (11,1) {API};
    
    \draw[fill=orange!20] (7,2.5) rectangle (9,3.5);
    \node at (8,3) {Files};
    
    \draw[fill=purple!20] (10,2.5) rectangle (12,3.5);
    \node at (11,3) {Tools};
    
    % Arrows
    \draw[thick, green, ->] (3,1) -- (4,1);
    \draw[thick, green, ->] (6,1) -- (7,1);
    \draw[thick, green, ->] (6,1.2) -- (10,1.2);
    \draw[thick, green, ->] (6,1.5) -- (7,3);
    \draw[thick, green, ->] (6,1.8) -- (10,3);
    
    \node[green, font=\Large] at (5,4) {\textbf{CONNECTED}};
\end{tikzpicture}
\end{center}

\textbf{Model Context Protocol (MCP)} is an open standard that enables AI assistants to securely connect to external tools and data sources.
\end{frame}

\begin{frame}{Why MCP Matters}
\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{For Developers:}
    \begin{itemize}
        \item $\langle$/$\rangle$ Build once, use everywhere
        \item $\triangleright$ Built-in security model
        \item $\uparrow$ Easy to implement
        \item $\circ$ Standardized interface
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{For Users:}
    \begin{itemize}
        \item \faPlus\ Extend AI capabilities
        \item \faDatabase\ Access live data
        \item \faTools\ Use custom tools
        \item \faSync\ Consistent experience
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Real-world examples:}
\begin{itemize}
    \item "Check my database for recent orders"
    \item "Get weather from my local weather station"  
    \item "Run my custom analysis script"
    \item "Update my project management tool"
\end{itemize}
\end{frame}

% Section 2: MCP Components
\section{MCP Architecture: The Three Components}

\begin{frame}{MCP Components Overview}
\begin{center}
\begin{tikzpicture}[scale=0.9]
    % Client
    \draw[fill=blue!20, thick] (0,3) rectangle (3,5);
    \node[align=center] at (1.5,4) {\textbf{MCP Client}\\(Cursor, Claude)\\Wants to use tools};
    
    % Server
    \draw[fill=green!20, thick] (5,3) rectangle (8,5);
    \node[align=center] at (6.5,4) {\textbf{MCP Server}\\(Your Project)\\Protocol translator};
    
    % Tool
    \draw[fill=orange!20, thick] (10,3) rectangle (13,5);
    \node[align=center] at (11.5,4) {\textbf{Actual Tool}\\(Business Logic)\\Does the real work};
    
    % Arrows with labels
    \draw[thick, <->] (3,4) -- (5,4);
    \node[above] at (4,4.2) {MCP Protocol};
    
    \draw[thick, <->] (8,4) -- (10,4);
    \node[above] at (9,4.2) {Function Calls};
    
    % Descriptions
    \node[align=center] at (1.5,2) {\footnotesize Discovers tools\\Makes requests\\Shows results};
    \node[align=center] at (6.5,2) {\footnotesize Exposes tools\\Handles protocol\\Validates requests};
    \node[align=center] at (11.5,2) {\footnotesize Quote database\\Weather API\\File system};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{Component 1: MCP Client}
\textbf{The AI Assistant that wants to use your tools}

\begin{itemize}
    \item \textbf{Examples:} Cursor IDE, Claude Desktop, Custom apps
    \item \textbf{Responsibilities:}
    \begin{itemize}
        \item Discover available tools from servers
        \item Present tool capabilities to users
        \item Send tool requests via MCP protocol
        \item Display results to users
    \end{itemize}
    \item \textbf{User Experience:}
\end{itemize}

\begin{lstlisting}[language=bash]
User: "What's today's quote?"
Client: Discovers quote server has get_quote_of_the_day tool
Client: Calls tool via MCP
Client: Shows quote to user
\end{lstlisting}

\textbf{Key Point:} The client doesn't know about your business logic - it just knows how to call tools through MCP.
\end{frame}

\begin{frame}[fragile]{Component 2: MCP Server}
\textbf{The bridge between MCP protocol and your actual tools}

\begin{columns}
\begin{column}{0.6\textwidth}
\textbf{Responsibilities:}
\begin{itemize}
    \item Implement MCP protocol
    \item Expose tool schemas
    \item Handle tool requests
    \item Return structured responses
    \item Manage security/permissions
\end{itemize}
\end{column}
\begin{column}{0.4\textwidth}
\textbf{Our Example:}\\
\texttt{mcp\_quote\_server.py}
\begin{itemize}
    \item Exposes 4 tools
    \item Validates requests  
    \item Calls quote backend
    \item Returns formatted JSON
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def get_random_quote(category: str = None):
    # MCP Server translates request
    result = quotes_backend.get_random_quote(category)  
    # Calls actual tool
    return [TextContent(type="text", text=result)]
    # Returns MCP response
\end{lstlisting}
\end{frame}

\begin{frame}[fragile]{Component 3: Actual Tool}
\textbf{Your business logic that does the real work}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Characteristics:}
\begin{itemize}
    \item Contains your core logic
    \item Independent of MCP
    \item Can be used standalone
    \item Easier to test and maintain
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{Our Example:}\\
\texttt{quotes\_backend.py}
\begin{itemize}
    \item Stores 20 quotes
    \item Implements categories
    \item Generates daily quotes
    \item Returns formatted strings
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
class QuotesBackend:
    def get_random_quote(self, category=None):
        # Pure business logic
        quotes = self.quotes
        if category:
            quotes = [q for q in quotes if q['category'] == category]
        return random.choice(quotes)
\end{lstlisting}

\textbf{Key Point:} Separation of concerns makes your code cleaner and more maintainable.
\end{frame}

% Section 3: Integration with Cursor
\section{Integration with Cursor IDE}

\begin{frame}[fragile]{Cursor Integration Overview}
\textbf{Cursor} has built-in MCP support for extending AI capabilities.

\begin{center}
\begin{tikzpicture}[scale=0.8]
    % User
    \draw[fill=blue!10] (0,0) rectangle (2,1.5);
    \node at (1,0.75) {User};
    
    % Cursor
    \draw[fill=purple!20] (3,0) rectangle (6,1.5);
    \node at (4.5,0.75) {Cursor IDE};
    
    % MCP Config
    \draw[fill=yellow!20] (3,2) rectangle (6,3);
    \node at (4.5,2.5) {\texttt{mcp.json}};
    
    % Your Server
    \draw[fill=green!20] (8,0) rectangle (11,1.5);
    \node at (9.5,0.75) {Quote Server};
    
    % Arrows
    \draw[->] (2,0.75) -- (3,0.75);
    \draw[->] (4.5,2) -- (4.5,1.5);
    \draw[->] (6,0.75) -- (8,0.75);
    
    % Labels
    \node[above] at (2.5,0.9) {Chat};
    \node[right] at (6.2,2.2) {Configures};
    \node[above] at (7,0.9) {MCP};
\end{tikzpicture}
\end{center}

\textbf{Steps:}
\begin{enumerate}
    \item Create MCP configuration file
    \item Point to your server executable
    \item Restart Cursor
    \item Start using tools naturally in chat
\end{enumerate}
\end{frame}

\begin{frame}[fragile]{Step 1: Create MCP Configuration}
\textbf{Location:}
\begin{itemize}
    \item \textbf{Linux/Mac:} \texttt{\~{}/.cursor/mcp.json}
    \item \textbf{Windows:} \texttt{\%APPDATA\%\textbackslash Cursor\textbackslash mcp.json}
\end{itemize}

\textbf{Content:}
\begin{lstlisting}[language=json]
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/absolute/path/to/run_server.py"],
      "env": {}
    }
  }
}
\end{lstlisting}

\begin{alertblock}{Important}
\begin{itemize}
    \item Use \textbf{absolute paths} - relative paths won't work
    \item Check that \texttt{python3} is in your PATH
    \item On Windows, you may need \texttt{python} instead of \texttt{python3}
\end{itemize}
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Step 2: Test the Integration}
\textbf{Restart Cursor completely}, then try these commands:

\begin{lstlisting}[language=bash]
# Natural language requests:
"What's the quote of the day?"
"Give me a random programming quote"  
"Show me all available quote categories"
"Get statistics about the quote collection"
\end{lstlisting}

\begin{center}
\begin{tikzpicture}[scale=0.7]
    % Flow
    \node[draw, fill=blue!10] at (0,0) {User types request};
    \node[draw, fill=purple!10] at (0,-1.5) {Cursor processes with AI};
    \node[draw, fill=green!10] at (0,-3) {AI calls MCP tool};
    \node[draw, fill=yellow!10] at (0,-4.5) {Server returns result};
    \node[draw, fill=orange!10] at (0,-6) {Cursor shows response};
    
    % Arrows
    \draw[->] (0,-0.3) -- (0,-1.2);
    \draw[->] (0,-1.8) -- (0,-2.7);
    \draw[->] (0,-3.3) -- (0,-4.2);
    \draw[->] (0,-4.8) -- (0,-5.7);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Troubleshooting Cursor Integration}
\begin{block}{Common Issues}
\textbf{❌ "Invalid config: mcpServers must be an object"}
\begin{itemize}
    \item Check JSON syntax (use a validator)
    \item Ensure \texttt{mcpServers} is the root object
\end{itemize}

\textbf{❌ "Tools not appearing"}
\begin{itemize}
    \item Restart Cursor completely
    \item Check absolute paths in config
    \item Test server manually: \texttt{python run\_server.py}
\end{itemize}

\textbf{❌ "Permission denied"}
\begin{itemize}
    \item Verify Python is in PATH
    \item Check file permissions
    \item Try \texttt{python} instead of \texttt{python3} on Windows
\end{itemize}
\end{block}

\textbf{Debug tip:} Run server with logging: \texttt{python run\_server.py 2> debug.log}
\end{frame}

% Section 4: Integration with Ollama
\section{Integration with Ollama}

\begin{frame}{Ollama + MCP: Current State}
\begin{center}
\begin{tikzpicture}
    % Ollama
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{Ollama}\\Local LLM};
    
    % Question mark
    \node[font=\Huge, red] at (4.5,1) {?};
    
    % MCP
    \draw[fill=green!20] (6,0) rectangle (9,2);
    \node[align=center] at (7.5,1) {\textbf{MCP}\\Tools};
\end{tikzpicture}
\end{center}

\textbf{Current Status:}
\begin{itemize}
    \item Ollama doesn't have \textbf{direct} MCP support yet
    \item But you can connect them through intermediate tools!
\end{itemize}

\begin{alertblock}{Good News}
The MCP ecosystem is rapidly growing. Several projects are building MCP bridges for Ollama.
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Ollama Integration Options}
\textbf{Option 1: Continue.dev (VS Code Extension)}
\begin{lstlisting}[language=json]
// settings.json in VS Code
{
  "continue.mcp": {
    "servers": {
      "quote-server": {
        "command": "python3",
        "args": ["/path/to/run_server.py"]
      }
    }
  }
}
\end{lstlisting}

\textbf{Option 2: Open WebUI}
\begin{itemize}
    \item Web interface for Ollama
    \item Plugin system supports MCP
    \item Install MCP plugin and configure servers
\end{itemize}

\textbf{Option 3: Custom Bridge}
\begin{itemize}
    \item Use Ollama's API to create your own MCP client
    \item Connect Ollama responses to MCP tool calls
    \item More control but requires more development
\end{itemize}
\end{frame}

\begin{frame}[fragile]{Building a Simple Ollama Bridge}
\textbf{Basic concept for connecting Ollama to MCP:}

\begin{lstlisting}[language=Python]
import ollama
import subprocess
import json

def call_mcp_tool(tool_name, params):
    # Call your MCP server
    result = subprocess.run([
        "python3", "run_server.py", 
        "--tool", tool_name,
        "--params", json.dumps(params)
    ], capture_output=True, text=True)
    return result.stdout

def chat_with_tools(prompt):
    # Get response from Ollama
    response = ollama.chat(model='llama2', messages=[
        {'role': 'user', 'content': prompt}
    ])
    
    # Parse if tool call needed (requires custom logic)
    if "quote" in prompt.lower():
        quote = call_mcp_tool("get_random_quote", {})
        return f"{response['message']['content']}\n\nHere's a quote: {quote}"
    
    return response['message']['content']
\end{lstlisting}

\textbf{Note:} This is a simplified example. Real implementation needs proper tool detection and parsing.
\end{frame}

% Section 5: What LLMs Need for MCP
\section{What LLMs Need for MCP Tool Calling}

\begin{frame}{LLM Requirements for Tool Calling}
\textbf{For an LLM to successfully use MCP tools, it needs:}

\begin{enumerate}
    \item \textbf{Tool Discovery} - What tools are available?
    \item \textbf{Schema Awareness} - How to call each tool?
    \item \textbf{Context Management} - Remember conversation state
    \item \textbf{Error Handling} - Deal with failures gracefully
    \item \textbf{Security} - Respect permissions and limits
\end{enumerate}

\vspace{1em}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    \node[draw, circle, fill=blue!20] at (0,0) {LLM};
    \node[draw, fill=green!20] at (3,1) {Tool Schema};
    \node[draw, fill=yellow!20] at (3,0) {Tool Call};
    \node[draw, fill=orange!20] at (3,-1) {Result};
    
    \draw[->] (0.5,0.3) -- (2.5,0.8);
    \draw[->] (0.5,0) -- (2.5,0);
    \draw[->] (2.5,-0.8) -- (0.5,-0.3);
    
    \node[above right] at (1.2,0.5) {\footnotesize Discover};
    \node[above] at (1.5,0.2) {\footnotesize Execute};  
    \node[below] at (1.2,-0.5) {\footnotesize Process};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{1. Tool Discovery}
\textbf{The LLM needs to know what tools exist and what they do.}

MCP servers expose this through the \texttt{list\_tools} method:

\begin{lstlisting}[language=json]
{
  "tools": [
    {
      "name": "get_random_quote",
      "description": "Get a random quote, optionally filtered by category",
      "inputSchema": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string", 
            "description": "Quote category (optional)"
          }
        }
      }
    }
  ]
}
\end{lstlisting}

\textbf{The LLM uses this to understand:}
\begin{itemize}
    \item Tool name and purpose
    \item Required vs optional parameters  
    \item Parameter types and constraints
\end{itemize}
\end{frame}

\begin{frame}[fragile]{2. Schema Awareness}
\textbf{The LLM must call tools with correct parameters.}

\textbf{Example: User says "Give me a programming quote"}

\begin{lstlisting}[language=json]
// LLM analyzes request and generates:
{
  "name": "get_random_quote",
  "arguments": {
    "category": "programming"
  }
}
\end{lstlisting}

\textbf{Schema validation ensures:}
\begin{itemize}
    \item Parameter types are correct (\texttt{string}, not \texttt{int})
    \item Required parameters are provided
    \item Values are within acceptable ranges
    \item No extra/unknown parameters
\end{itemize}

\textbf{Bad Example:}
\begin{lstlisting}[language=json]
// This would fail validation:
{"name": "get_random_quote", "arguments": {"category": 123}}
\end{lstlisting}
\end{frame}

\begin{frame}{3. Context Management}
\textbf{LLMs need to maintain conversation state across tool calls.}

\textbf{Example conversation:}
\begin{enumerate}
    \item User: "Get me a quote about programming"
    \item LLM: Calls \texttt{get\_random\_quote(category="programming")}
    \item Server: Returns programming quote
    \item User: "Get another one from the same category"
    \item LLM: Remembers context, calls same tool with same category
\end{enumerate}

\vspace{1em}
\textbf{Context challenges:}
\begin{itemize}
    \item Remember previous tool calls and results
    \item Understand references like "same category", "that file", "the previous result"
    \item Chain tool calls when needed
    \item Maintain state across long conversations
\end{itemize}

\textbf{Advanced:} Some tools may return session IDs or state tokens that need to be preserved for subsequent calls.
\end{frame}

\begin{frame}[fragile]{4. Error Handling}
\textbf{Tools can fail - LLMs must handle errors gracefully.}

\textbf{Common error scenarios:}
\begin{lstlisting}[language=json]
// Tool not found
{"error": "Unknown tool: get_quote_by_id"}

// Invalid parameters  
{"error": "category 'invalid' not found"}

// Server error
{"error": "Quote database temporarily unavailable"}

// Permission denied
{"error": "User not authorized for premium quotes"}
\end{lstlisting}

\textbf{Good LLM error handling:}
\begin{itemize}
    \item Parse error messages and explain to user
    \item Suggest alternatives or corrections
    \item Retry with different parameters if appropriate
    \item Fall back to other tools or general knowledge
\end{itemize}

\textbf{Example:} "I couldn't find quotes in the 'sports' category. Available categories are: programming, life, wisdom, motivation, work, humor, technology."
\end{frame}

\begin{frame}{5. Security and Permissions}
\textbf{MCP includes built-in security features that LLMs must respect.}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Permission Types:}
\begin{itemize}
    \item Tool access rights
    \item Parameter restrictions  
    \item Rate limiting
    \item Resource quotas
    \item User authentication
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{LLM Responsibilities:}
\begin{itemize}
    \item Check permissions before calls
    \item Handle permission errors
    \item Respect rate limits
    \item Not expose sensitive info
    \item Ask for user consent
\end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Security Best Practices:}
\begin{itemize}
    \item Never expose API keys or credentials
    \item Validate all user inputs before tool calls  
    \item Implement proper authentication flows
    \item Log tool usage for audit purposes
    \item Use principle of least privilege
\end{itemize}
\end{frame}

% Section 6: Hands-on Demo
\section{Hands-on: Building Your First MCP Tool}

\begin{frame}[fragile]{Demo: Let's Build Together!}
\textbf{We'll extend our quote server with a new tool: \texttt{search\_quotes}}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def search_quotes(search_term: str):
    """Search for quotes containing specific text"""
    results = quotes_backend.search_quotes(search_term)
    return [TextContent(type="text", text=results)]
\end{lstlisting}

\textbf{Your turn to try:}
\begin{enumerate}
    \item Add the method to \texttt{quotes\_backend.py}
    \item Implement text search functionality
    \item Test with the MCP server
    \item Try it in Cursor: "Search for quotes about 'coding'"
\end{enumerate}

\vspace{1em}
\textbf{Challenge ideas:}
\begin{itemize}
    \item Add a weather tool
    \item Create a simple calculator
    \item Build a file search tool
    \item Make a note-taking system
\end{itemize}
\end{frame}

% Conclusion
\section{Wrap-up and Next Steps}

\begin{frame}{Key Takeaways}
\begin{center}
\Large\textbf{🎯 You now understand:}
\end{center}

\begin{itemize}
    \item \textbf{What MCP is:} A standard protocol for connecting AI to tools
    \item \textbf{The 3 components:} Client, Server, and Actual Tool  
    \item \textbf{Cursor integration:} Configure \texttt{mcp.json} and restart
    \item \textbf{Ollama options:} Use bridges and wrappers
    \item \textbf{LLM requirements:} Discovery, schema, context, errors, security
\end{itemize}

\vspace{1em}
\begin{center}
\begin{tikzpicture}
    \node[draw, fill=green!20, font=\Large] at (0,0) {\textbf{Ready to build!}};
    \draw[thick, green] (-2,-0.5) rectangle (2,0.5);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Next Steps for Hackathon}
\textbf{🚀 Ready to hack? Try these ideas:}

\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{Beginner Projects:}
    \begin{itemize}
        \item Extend the quote server
        \item Build a simple calculator
        \item Create a todo list tool
        \item Make a random joke generator
    \end{itemize}
    
    \textbf{Intermediate Projects:}
    \begin{itemize}
        \item Weather API integration
        \item File system navigator
        \item Database query tool
        \item Code snippet manager
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{Advanced Projects:}
    \begin{itemize}
        \item Multi-tool workflows
        \item Authentication systems
        \item Real-time data streams
        \item Custom Ollama bridge
    \end{itemize}
    
    \textbf{Resources:}
    \begin{itemize}
        \item \texttt{README.md} in project
        \item MCP specification docs
        \item Python SDK examples
        \item Community Discord
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\begin{center}
\textbf{Remember:} Start simple, iterate quickly, and have fun! 🎉
\end{center}
\end{frame}

\begin{frame}
\begin{center}
\Huge\textbf{Thank You!}

\vspace{2em}
\Large Questions \& Discussion

\vspace{2em}
\normalsize
\textbf{Resources:}\\
\texttt{github.com/your-repo/MCPtrials}\\
\texttt{docs.cursor.com/context/mcp}\\
\texttt{spec.modelcontextprotocol.io}

\vspace{1em}
\textbf{Happy Hacking! 🚀}
\end{center}
\end{frame}

\end{document}

```

```latex
\documentclass[aspectratio=169]{beamer}

% Theme
\usetheme{Madrid}
\usecolortheme{default}

% Packages
\usepackage[utf8]{inputenc}
\usepackage[english]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{tikz}
% \usepackage{fontawesome} % Commented out - not available on all systems

% Title page
\title[MCP Introduction]{Model Context Protocol (MCP)}
\subtitle{Connecting AI Assistants to Custom Tools}
\author{HackerSpace Biel/Bienne}
\institute{Hackathon Workshop}
\date{\today}

% Code style
\lstset{
    basicstyle=\ttfamily\footnotesize,
    backgroundcolor=\color{gray!10},
    frame=single,
    breaklines=true,
    keywordstyle=\color{blue},
    stringstyle=\color{red},
    commentstyle=\color{green!50!black},
    language=Python
}

% Custom commands
\newcommand{\mcp}{\textbf{MCP}}
\newcommand{\llm}{\textbf{LLM}}

\begin{document}

% Title slide
\begin{frame}
\titlepage
\end{frame}

% Outline
\begin{frame}{Outline}
\tableofcontents
\end{frame}

% Section 1: What is MCP?
\section{What is MCP and Why Do We Need It?}

\begin{frame}{The Problem: Isolated AI Assistants}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(ChatGPT, Claude)};
    
    % Barriers
    \draw[thick, red] (4,0) -- (4,2);
    \draw[thick, red] (5,0) -- (5,2);
    
    % External tools
    \draw[fill=green!20] (6,0.5) rectangle (8,1.5);
    \node at (7,1) {Database};
    
    \draw[fill=yellow!20] (9,0.5) rectangle (11,1.5);
    \node at (10,1) {API};
    
    \draw[fill=orange!20] (6,2.5) rectangle (8,3.5);
    \node at (7,3) {Files};
    
    \draw[fill=purple!20] (9,2.5) rectangle (11,3.5);
    \node at (10,3) {Tools};
    
    \node[red, font=\Large] at (4.5,4) {\textbf{ISOLATED}};
\end{tikzpicture}
\end{center}

\begin{itemize}
    \item AI assistants can't access your custom tools
    \item No standardized way to extend capabilities
    \item Each system has different integration methods
\end{itemize}
\end{frame}

\begin{frame}{The Solution: Model Context Protocol}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    % AI Assistant
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{AI Assistant}\\(Cursor, Claude)};
    
    % MCP Bridge
    \draw[fill=cyan!20] (4,0) rectangle (6,2);
    \node[align=center] at (5,1) {\textbf{MCP}\\Protocol};
    
    % External tools
    \draw[fill=green!20] (7,0.5) rectangle (9,1.5);
    \node at (8,1) {Database};
    
    \draw[fill=yellow!20] (10,0.5) rectangle (12,1.5);
    \node at (11,1) {API};
    
    \draw[fill=orange!20] (7,2.5) rectangle (9,3.5);
    \node at (8,3) {Files};
    
    \draw[fill=purple!20] (10,2.5) rectangle (12,3.5);
    \node at (11,3) {Tools};
    
    % Arrows
    \draw[thick, green, ->] (3,1) -- (4,1);
    \draw[thick, green, ->] (6,1) -- (7,1);
    \draw[thick, green, ->] (6,1.2) -- (10,1.2);
    \draw[thick, green, ->] (6,1.5) -- (7,3);
    \draw[thick, green, ->] (6,1.8) -- (10,3);
    
    \node[green, font=\Large] at (5,4) {\textbf{CONNECTED}};
\end{tikzpicture}
\end{center}

\textbf{Model Context Protocol (MCP)} is an open standard that enables AI assistants to securely connect to external tools and data sources.
\end{frame}

\begin{frame}{Why MCP Matters}
\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{For Developers:}
    \begin{itemize}
        \item $\langle$/$\rangle$ Build once, use everywhere
        \item $\triangleright$ Built-in security model
        \item $\uparrow$ Easy to implement
        \item $\circ$ Standardized interface
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{For Users:}
    \begin{itemize}
        \item $+$ Extend AI capabilities
        \item $\square$ Access live data
        \item $\triangleright$ Use custom tools
        \item $\leftrightarrow$ Consistent experience
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Real-world examples:}
\begin{itemize}
    \item "Check my database for recent orders"
    \item "Get weather from my local weather station"  
    \item "Run my custom analysis script"
    \item "Update my project management tool"
\end{itemize}
\end{frame}

% Section 2: MCP Components
\section{MCP Architecture: The Three Components}

\begin{frame}{MCP Components Overview}
\begin{center}
\begin{tikzpicture}[scale=0.9]
    % Client
    \draw[fill=blue!20, thick] (0,3) rectangle (3,5);
    \node[align=center] at (1.5,4) {\textbf{MCP Client}\\(Cursor, Claude)\\Wants to use tools};
    
    % Server
    \draw[fill=green!20, thick] (5,3) rectangle (8,5);
    \node[align=center] at (6.5,4) {\textbf{MCP Server}\\(Your Project)\\Protocol translator};
    
    % Tool
    \draw[fill=orange!20, thick] (10,3) rectangle (13,5);
    \node[align=center] at (11.5,4) {\textbf{Actual Tool}\\(Business Logic)\\Does the real work};
    
    % Arrows with labels
    \draw[thick, <->] (3,4) -- (5,4);
    \node[above] at (4,4.2) {MCP Protocol};
    
    \draw[thick, <->] (8,4) -- (10,4);
    \node[above] at (9,4.2) {Function Calls};
    
    % Descriptions
    \node[align=center] at (1.5,2) {\footnotesize Discovers tools\\Makes requests\\Shows results};
    \node[align=center] at (6.5,2) {\footnotesize Exposes tools\\Handles protocol\\Validates requests};
    \node[align=center] at (11.5,2) {\footnotesize Quote database\\Weather API\\File system};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{Component 1: MCP Client}
\textbf{The AI Assistant that wants to use your tools}

\begin{itemize}
    \item \textbf{Examples:} Cursor IDE, Claude Desktop, Custom apps
    \item \textbf{Responsibilities:}
    \begin{itemize}
        \item Discover available tools from servers
        \item Present tool capabilities to users
        \item Send tool requests via MCP protocol
        \item Display results to users
    \end{itemize}
    \item \textbf{User Experience:}
\end{itemize}

\begin{lstlisting}[language=bash]
User: "What's today's quote?"
Client: Discovers quote server has get_quote_of_the_day tool
Client: Calls tool via MCP
Client: Shows quote to user
\end{lstlisting}

\textbf{Key Point:} The client doesn't know about your business logic - it just knows how to call tools through MCP.
\end{frame}

\begin{frame}[fragile]{Component 2: MCP Server}
\textbf{The bridge between MCP protocol and your actual tools}

\begin{columns}
\begin{column}{0.6\textwidth}
\textbf{Responsibilities:}
\begin{itemize}
    \item Implement MCP protocol
    \item Expose tool schemas
    \item Handle tool requests
    \item Return structured responses
    \item Manage security/permissions
\end{itemize}
\end{column}
\begin{column}{0.4\textwidth}
\textbf{Our Example:}\\
\texttt{mcp\_quote\_server.py}
\begin{itemize}
    \item Exposes 4 tools
    \item Validates requests  
    \item Calls quote backend
    \item Returns formatted JSON
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def get_random_quote(category: str = None):
    # MCP Server translates request
    result = quotes_backend.get_random_quote(category)  
    # Calls actual tool
    return [TextContent(type="text", text=result)]
    # Returns MCP response
\end{lstlisting}
\end{frame}

\begin{frame}[fragile]{Component 3: Actual Tool}
\textbf{Your business logic that does the real work}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Characteristics:}
\begin{itemize}
    \item Contains your core logic
    \item Independent of MCP
    \item Can be used standalone
    \item Easier to test and maintain
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{Our Example:}\\
\texttt{quotes\_backend.py}
\begin{itemize}
    \item Stores 20 quotes
    \item Implements categories
    \item Generates daily quotes
    \item Returns formatted strings
\end{itemize}
\end{column}
\end{columns}

\begin{lstlisting}[language=Python]
class QuotesBackend:
    def get_random_quote(self, category=None):
        # Pure business logic
        quotes = self.quotes
        if category:
            quotes = [q for q in quotes if q['category'] == category]
        return random.choice(quotes)
\end{lstlisting}

\textbf{Key Point:} Separation of concerns makes your code cleaner and more maintainable.
\end{frame}

% Section 3: Integration with Cursor
\section{Integration with Cursor IDE}

\begin{frame}[fragile]{Cursor Integration Overview}
\textbf{Cursor} has built-in MCP support for extending AI capabilities.

\begin{center}
\begin{tikzpicture}[scale=0.8]
    % User
    \draw[fill=blue!10] (0,0) rectangle (2,1.5);
    \node at (1,0.75) {User};
    
    % Cursor
    \draw[fill=purple!20] (3,0) rectangle (6,1.5);
    \node at (4.5,0.75) {Cursor IDE};
    
    % MCP Config
    \draw[fill=yellow!20] (3,2) rectangle (6,3);
    \node at (4.5,2.5) {\texttt{mcp.json}};
    
    % Your Server
    \draw[fill=green!20] (8,0) rectangle (11,1.5);
    \node at (9.5,0.75) {Quote Server};
    
    % Arrows
    \draw[->] (2,0.75) -- (3,0.75);
    \draw[->] (4.5,2) -- (4.5,1.5);
    \draw[->] (6,0.75) -- (8,0.75);
    
    % Labels
    \node[above] at (2.5,0.9) {Chat};
    \node[right] at (6.2,2.2) {Configures};
    \node[above] at (7,0.9) {MCP};
\end{tikzpicture}
\end{center}

\textbf{Steps:}
\begin{enumerate}
    \item Create MCP configuration file
    \item Point to your server executable
    \item Restart Cursor
    \item Start using tools naturally in chat
\end{enumerate}
\end{frame}

\begin{frame}[fragile]{Step 1: Create MCP Configuration}
\textbf{Location:}
\begin{itemize}
    \item \textbf{Linux/Mac:} \texttt{\~{}/.cursor/mcp.json}
    \item \textbf{Windows:} \texttt{\%APPDATA\%\textbackslash Cursor\textbackslash mcp.json}
\end{itemize}

\textbf{Content:}
\begin{lstlisting}[language=json]
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/absolute/path/to/run_server.py"],
      "env": {}
    }
  }
}
\end{lstlisting}

\begin{alertblock}{Important}
\begin{itemize}
    \item Use \textbf{absolute paths} - relative paths won't work
    \item Check that \texttt{python3} is in your PATH
    \item On Windows, you may need \texttt{python} instead of \texttt{python3}
\end{itemize}
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Step 2: Test the Integration}
\textbf{Restart Cursor completely}, then try these commands:

\begin{lstlisting}[language=bash]
# Natural language requests:
"What's the quote of the day?"
"Give me a random programming quote"  
"Show me all available quote categories"
"Get statistics about the quote collection"
\end{lstlisting}

\begin{center}
\begin{tikzpicture}[scale=0.7]
    % Flow
    \node[draw, fill=blue!10] at (0,0) {User types request};
    \node[draw, fill=purple!10] at (0,-1.5) {Cursor processes with AI};
    \node[draw, fill=green!10] at (0,-3) {AI calls MCP tool};
    \node[draw, fill=yellow!10] at (0,-4.5) {Server returns result};
    \node[draw, fill=orange!10] at (0,-6) {Cursor shows response};
    
    % Arrows
    \draw[->] (0,-0.3) -- (0,-1.2);
    \draw[->] (0,-1.8) -- (0,-2.7);
    \draw[->] (0,-3.3) -- (0,-4.2);
    \draw[->] (0,-4.8) -- (0,-5.7);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Troubleshooting Cursor Integration}
\begin{block}{Common Issues}
\textbf{❌ "Invalid config: mcpServers must be an object"}
\begin{itemize}
    \item Check JSON syntax (use a validator)
    \item Ensure \texttt{mcpServers} is the root object
\end{itemize}

\textbf{❌ "Tools not appearing"}
\begin{itemize}
    \item Restart Cursor completely
    \item Check absolute paths in config
    \item Test server manually: \texttt{python run\_server.py}
\end{itemize}

\textbf{❌ "Permission denied"}
\begin{itemize}
    \item Verify Python is in PATH
    \item Check file permissions
    \item Try \texttt{python} instead of \texttt{python3} on Windows
\end{itemize}
\end{block}

\textbf{Debug tip:} Run server with logging: \texttt{python run\_server.py 2> debug.log}
\end{frame}

% Section 4: Integration with Ollama
\section{Integration with Ollama}

\begin{frame}{Ollama + MCP: Current State}
\begin{center}
\begin{tikzpicture}
    % Ollama
    \draw[fill=blue!20] (0,0) rectangle (3,2);
    \node[align=center] at (1.5,1) {\textbf{Ollama}\\Local LLM};
    
    % Question mark
    \node[font=\Huge, red] at (4.5,1) {?};
    
    % MCP
    \draw[fill=green!20] (6,0) rectangle (9,2);
    \node[align=center] at (7.5,1) {\textbf{MCP}\\Tools};
\end{tikzpicture}
\end{center}

\textbf{Current Status:}
\begin{itemize}
    \item Ollama doesn't have \textbf{direct} MCP support yet
    \item But you can connect them through intermediate tools!
\end{itemize}

\begin{alertblock}{Good News}
The MCP ecosystem is rapidly growing. Several projects are building MCP bridges for Ollama.
\end{alertblock}
\end{frame}

\begin{frame}[fragile]{Ollama Integration Options}
\textbf{Option 1: Continue.dev (VS Code Extension)}
\begin{lstlisting}[language=json]
// settings.json in VS Code
{
  "continue.mcp": {
    "servers": {
      "quote-server": {
        "command": "python3",
        "args": ["/path/to/run_server.py"]
      }
    }
  }
}
\end{lstlisting}

\textbf{Option 2: Open WebUI}
\begin{itemize}
    \item Web interface for Ollama
    \item Plugin system supports MCP
    \item Install MCP plugin and configure servers
\end{itemize}

\textbf{Option 3: Custom Bridge}
\begin{itemize}
    \item Use Ollama's API to create your own MCP client
    \item Connect Ollama responses to MCP tool calls
    \item More control but requires more development
\end{itemize}
\end{frame}

\begin{frame}[fragile]{Building a Simple Ollama Bridge}
\textbf{Basic concept for connecting Ollama to MCP:}

\begin{lstlisting}[language=Python]
import ollama
import subprocess
import json

def call_mcp_tool(tool_name, params):
    # Call your MCP server
    result = subprocess.run([
        "python3", "run_server.py", 
        "--tool", tool_name,
        "--params", json.dumps(params)
    ], capture_output=True, text=True)
    return result.stdout

def chat_with_tools(prompt):
    # Get response from Ollama
    response = ollama.chat(model='llama2', messages=[
        {'role': 'user', 'content': prompt}
    ])
    
    # Parse if tool call needed (requires custom logic)
    if "quote" in prompt.lower():
        quote = call_mcp_tool("get_random_quote", {})
        return f"{response['message']['content']}\n\nHere's a quote: {quote}"
    
    return response['message']['content']
\end{lstlisting}

\textbf{Note:} This is a simplified example. Real implementation needs proper tool detection and parsing.
\end{frame}

% Section 5: What LLMs Need for MCP
\section{What LLMs Need for MCP Tool Calling}

\begin{frame}{LLM Requirements for Tool Calling}
\textbf{For an LLM to successfully use MCP tools, it needs:}

\begin{enumerate}
    \item \textbf{Tool Discovery} - What tools are available?
    \item \textbf{Schema Awareness} - How to call each tool?
    \item \textbf{Context Management} - Remember conversation state
    \item \textbf{Error Handling} - Deal with failures gracefully
    \item \textbf{Security} - Respect permissions and limits
\end{enumerate}

\vspace{1em}
\begin{center}
\begin{tikzpicture}[scale=0.8]
    \node[draw, circle, fill=blue!20] at (0,0) {LLM};
    \node[draw, fill=green!20] at (3,1) {Tool Schema};
    \node[draw, fill=yellow!20] at (3,0) {Tool Call};
    \node[draw, fill=orange!20] at (3,-1) {Result};
    
    \draw[->] (0.5,0.3) -- (2.5,0.8);
    \draw[->] (0.5,0) -- (2.5,0);
    \draw[->] (2.5,-0.8) -- (0.5,-0.3);
    
    \node[above right] at (1.2,0.5) {\footnotesize Discover};
    \node[above] at (1.5,0.2) {\footnotesize Execute};  
    \node[below] at (1.2,-0.5) {\footnotesize Process};
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}[fragile]{1. Tool Discovery}
\textbf{The LLM needs to know what tools exist and what they do.}

MCP servers expose this through the \texttt{list\_tools} method:

\begin{lstlisting}[language=json]
{
  "tools": [
    {
      "name": "get_random_quote",
      "description": "Get a random quote, optionally filtered by category",
      "inputSchema": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string", 
            "description": "Quote category (optional)"
          }
        }
      }
    }
  ]
}
\end{lstlisting}

\textbf{The LLM uses this to understand:}
\begin{itemize}
    \item Tool name and purpose
    \item Required vs optional parameters  
    \item Parameter types and constraints
\end{itemize}
\end{frame}

\begin{frame}[fragile]{2. Schema Awareness}
\textbf{The LLM must call tools with correct parameters.}

\textbf{Example: User says "Give me a programming quote"}

\begin{lstlisting}[language=json]
// LLM analyzes request and generates:
{
  "name": "get_random_quote",
  "arguments": {
    "category": "programming"
  }
}
\end{lstlisting}

\textbf{Schema validation ensures:}
\begin{itemize}
    \item Parameter types are correct (\texttt{string}, not \texttt{int})
    \item Required parameters are provided
    \item Values are within acceptable ranges
    \item No extra/unknown parameters
\end{itemize}

\textbf{Bad Example:}
\begin{lstlisting}[language=json]
// This would fail validation:
{"name": "get_random_quote", "arguments": {"category": 123}}
\end{lstlisting}
\end{frame}

\begin{frame}{3. Context Management}
\textbf{LLMs need to maintain conversation state across tool calls.}

\textbf{Example conversation:}
\begin{enumerate}
    \item User: "Get me a quote about programming"
    \item LLM: Calls \texttt{get\_random\_quote(category="programming")}
    \item Server: Returns programming quote
    \item User: "Get another one from the same category"
    \item LLM: Remembers context, calls same tool with same category
\end{enumerate}

\vspace{1em}
\textbf{Context challenges:}
\begin{itemize}
    \item Remember previous tool calls and results
    \item Understand references like "same category", "that file", "the previous result"
    \item Chain tool calls when needed
    \item Maintain state across long conversations
\end{itemize}

\textbf{Advanced:} Some tools may return session IDs or state tokens that need to be preserved for subsequent calls.
\end{frame}

\begin{frame}[fragile]{4. Error Handling}
\textbf{Tools can fail - LLMs must handle errors gracefully.}

\textbf{Common error scenarios:}
\begin{lstlisting}[language=json]
// Tool not found
{"error": "Unknown tool: get_quote_by_id"}

// Invalid parameters  
{"error": "category 'invalid' not found"}

// Server error
{"error": "Quote database temporarily unavailable"}

// Permission denied
{"error": "User not authorized for premium quotes"}
\end{lstlisting}

\textbf{Good LLM error handling:}
\begin{itemize}
    \item Parse error messages and explain to user
    \item Suggest alternatives or corrections
    \item Retry with different parameters if appropriate
    \item Fall back to other tools or general knowledge
\end{itemize}

\textbf{Example:} "I couldn't find quotes in the 'sports' category. Available categories are: programming, life, wisdom, motivation, work, humor, technology."
\end{frame}

\begin{frame}{5. Security and Permissions}
\textbf{MCP includes built-in security features that LLMs must respect.}

\begin{columns}
\begin{column}{0.5\textwidth}
\textbf{Permission Types:}
\begin{itemize}
    \item Tool access rights
    \item Parameter restrictions  
    \item Rate limiting
    \item Resource quotas
    \item User authentication
\end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
\textbf{LLM Responsibilities:}
\begin{itemize}
    \item Check permissions before calls
    \item Handle permission errors
    \item Respect rate limits
    \item Not expose sensitive info
    \item Ask for user consent
\end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\textbf{Security Best Practices:}
\begin{itemize}
    \item Never expose API keys or credentials
    \item Validate all user inputs before tool calls  
    \item Implement proper authentication flows
    \item Log tool usage for audit purposes
    \item Use principle of least privilege
\end{itemize}
\end{frame}

% Section 6: Hands-on Demo
\section{Hands-on: Building Your First MCP Tool}

\begin{frame}[fragile]{Demo: Let's Build Together!}
\textbf{We'll extend our quote server with a new tool: \texttt{search\_quotes}}

\begin{lstlisting}[language=Python]
@server.call_tool()
async def search_quotes(search_term: str):
    """Search for quotes containing specific text"""
    results = quotes_backend.search_quotes(search_term)
    return [TextContent(type="text", text=results)]
\end{lstlisting}

\textbf{Your turn to try:}
\begin{enumerate}
    \item Add the method to \texttt{quotes\_backend.py}
    \item Implement text search functionality
    \item Test with the MCP server
    \item Try it in Cursor: "Search for quotes about 'coding'"
\end{enumerate}

\vspace{1em}
\textbf{Challenge ideas:}
\begin{itemize}
    \item Add a weather tool
    \item Create a simple calculator
    \item Build a file search tool
    \item Make a note-taking system
\end{itemize}
\end{frame}

% Conclusion
\section{Wrap-up and Next Steps}

\begin{frame}{Key Takeaways}
\begin{center}
\Large\textbf{🎯 You now understand:}
\end{center}

\begin{itemize}
    \item \textbf{What MCP is:} A standard protocol for connecting AI to tools
    \item \textbf{The 3 components:} Client, Server, and Actual Tool  
    \item \textbf{Cursor integration:} Configure \texttt{mcp.json} and restart
    \item \textbf{Ollama options:} Use bridges and wrappers
    \item \textbf{LLM requirements:} Discovery, schema, context, errors, security
\end{itemize}

\vspace{1em}
\begin{center}
\begin{tikzpicture}
    \node[draw, fill=green!20, font=\Large] at (0,0) {\textbf{Ready to build!}};
    \draw[thick, green] (-2,-0.5) rectangle (2,0.5);
\end{tikzpicture}
\end{center}
\end{frame}

\begin{frame}{Next Steps for Hackathon}
\textbf{🚀 Ready to hack? Try these ideas:}

\begin{columns}
\begin{column}{0.5\textwidth}
    \textbf{Beginner Projects:}
    \begin{itemize}
        \item Extend the quote server
        \item Build a simple calculator
        \item Create a todo list tool
        \item Make a random joke generator
    \end{itemize}
    
    \textbf{Intermediate Projects:}
    \begin{itemize}
        \item Weather API integration
        \item File system navigator
        \item Database query tool
        \item Code snippet manager
    \end{itemize}
\end{column}
\begin{column}{0.5\textwidth}
    \textbf{Advanced Projects:}
    \begin{itemize}
        \item Multi-tool workflows
        \item Authentication systems
        \item Real-time data streams
        \item Custom Ollama bridge
    \end{itemize}
    
    \textbf{Resources:}
    \begin{itemize}
        \item \texttt{README.md} in project
        \item MCP specification docs
        \item Python SDK examples
        \item Community Discord
    \end{itemize}
\end{column}
\end{columns}

\vspace{1em}
\begin{center}
\textbf{Remember:} Start simple, iterate quickly, and have fun! 🎉
\end{center}
\end{frame}

\begin{frame}
\begin{center}
\Huge\textbf{Thank You!}

\vspace{2em}
\Large Questions \& Discussion

\vspace{2em}
\normalsize
\textbf{Resources:}\\
\texttt{github.com/your-repo/MCPtrials}\\
\texttt{docs.cursor.com/context/mcp}\\
\texttt{spec.modelcontextprotocol.io}

\vspace{1em}
\textbf{Happy Hacking! 🚀}
\end{center}
\end{frame}

\end{document}

```

```shellscript
#!/bin/bash

# Build script for MCP presentation
# Usage: ./build_presentation.sh [clean]

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
TEX_FILE="mcp_presentation.tex"
PDF_FILE="mcp_presentation.pdf"
LOG_FILE="mcp_presentation.log"

echo -e "${BLUE}🎯 MCP Presentation Build Script${NC}"
echo "=================================="

# Function to clean auxiliary files
clean_aux_files() {
    echo -e "${YELLOW}🧹 Cleaning auxiliary files...${NC}"
    rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz
    echo -e "${GREEN}✅ Auxiliary files cleaned${NC}"
}

# Function to check requirements
check_requirements() {
    echo -e "${BLUE}🔍 Checking requirements...${NC}"
    
    if ! command -v pdflatex &> /dev/null; then
        echo -e "${RED}❌ Error: pdflatex not found!${NC}"
        echo "Please install LaTeX (e.g., texlive-latex-base, texlive-latex-extra)"
        echo "Ubuntu/Debian: sudo apt-get install texlive-latex-base texlive-latex-extra"
        echo "macOS: brew install mactex"
        exit 1
    fi
    
    if [ ! -f "$TEX_FILE" ]; then
        echo -e "${RED}❌ Error: $TEX_FILE not found!${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Requirements check passed${NC}"
}

# Function to build PDF
build_pdf() {
    echo -e "${BLUE}🔨 Building PDF presentation...${NC}"
    echo "Input file: $TEX_FILE"
    echo "Output file: $PDF_FILE"
    echo ""
    
    # First pass
    echo -e "${YELLOW}📝 Running pdflatex (first pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ First pass completed${NC}"
    else
        echo -e "${RED}❌ First pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Second pass (for references, table of contents, etc.)
    echo -e "${YELLOW}📝 Running pdflatex (second pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Second pass completed${NC}"
    else
        echo -e "${RED}❌ Second pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Check if PDF was created
    if [ -f "$PDF_FILE" ]; then
        FILE_SIZE=$(du -h "$PDF_FILE" | cut -f1)
        PAGES=$(pdfinfo "$PDF_FILE" 2>/dev/null | grep "Pages:" | awk '{print $2}' || echo "?")
        echo -e "${GREEN}🎉 SUCCESS! PDF created: $PDF_FILE ($FILE_SIZE, $PAGES pages)${NC}"
    else
        echo -e "${RED}❌ Error: PDF file not created${NC}"
        exit 1
    fi
}

# Function to open PDF (optional)
open_pdf() {
    echo ""
    read -p "Would you like to open the PDF? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${BLUE}📖 Opening PDF...${NC}"
        
        # Try different PDF viewers
        if command -v xdg-open &> /dev/null; then
            xdg-open "$PDF_FILE" &
        elif command -v open &> /dev/null; then  # macOS
            open "$PDF_FILE" &
        elif command -v evince &> /dev/null; then
            evince "$PDF_FILE" &
        elif command -v okular &> /dev/null; then
            okular "$PDF_FILE" &
        else
            echo -e "${YELLOW}⚠️  Could not find a PDF viewer. Please open $PDF_FILE manually.${NC}"
        fi
    fi
}

# Main script logic
main() {
    # Handle command line arguments
    if [ "$1" = "clean" ]; then
        clean_aux_files
        if [ "$2" != "build" ]; then
            exit 0
        fi
    fi
    
    # Build process
    check_requirements
    build_pdf
    
    # Optional cleanup
    echo ""
    read -p "Clean up auxiliary files? (Y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        clean_aux_files
    fi
    
    # Optional PDF opening
    open_pdf
    
    echo ""
    echo -e "${GREEN}🚀 All done! Your presentation is ready for the hackathon!${NC}"
    echo -e "📁 File: $(pwd)/$PDF_FILE"
}

# Handle script interruption
trap 'echo -e "\n${YELLOW}⚠️  Build interrupted${NC}"; exit 1' INT TERM

# Run main function
main "$@"

```

```shellscript
#!/bin/bash

# Build script for MCP presentation
# Usage: ./build_presentation.sh [clean|help]

# Function to show usage
show_usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  help, -h, --help    Show this help message"
    echo "  clean              Clean auxiliary files only"
    echo "  clean build        Clean auxiliary files and build PDF"
    echo ""
    echo "Examples:"
    echo "  $0                 Build the PDF presentation"
    echo "  $0 clean           Clean auxiliary files only"
    echo "  $0 clean build     Clean first, then build"
    echo ""
}

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
TEX_FILE="mcp_presentation.tex"
PDF_FILE="mcp_presentation.pdf"
LOG_FILE="mcp_presentation.log"

echo -e "${BLUE}🎯 MCP Presentation Build Script${NC}"
echo "=================================="

# Function to clean auxiliary files
clean_aux_files() {
    echo -e "${YELLOW}🧹 Cleaning auxiliary files...${NC}"
    rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz
    echo -e "${GREEN}✅ Auxiliary files cleaned${NC}"
}

# Function to check requirements
check_requirements() {
    echo -e "${BLUE}🔍 Checking requirements...${NC}"
    
    if ! command -v pdflatex &> /dev/null; then
        echo -e "${RED}❌ Error: pdflatex not found!${NC}"
        echo "Please install LaTeX (e.g., texlive-latex-base, texlive-latex-extra)"
        echo "Ubuntu/Debian: sudo apt-get install texlive-latex-base texlive-latex-extra"
        echo "macOS: brew install mactex"
        exit 1
    fi
    
    if [ ! -f "$TEX_FILE" ]; then
        echo -e "${RED}❌ Error: $TEX_FILE not found!${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Requirements check passed${NC}"
}

# Function to build PDF
build_pdf() {
    echo -e "${BLUE}🔨 Building PDF presentation...${NC}"
    echo "Input file: $TEX_FILE"
    echo "Output file: $PDF_FILE"
    echo ""
    
    # First pass
    echo -e "${YELLOW}📝 Running pdflatex (first pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ First pass completed${NC}"
    else
        echo -e "${RED}❌ First pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Second pass (for references, table of contents, etc.)
    echo -e "${YELLOW}📝 Running pdflatex (second pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Second pass completed${NC}"
    else
        echo -e "${RED}❌ Second pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Check if PDF was created
    if [ -f "$PDF_FILE" ]; then
        FILE_SIZE=$(du -h "$PDF_FILE" | cut -f1)
        PAGES=$(pdfinfo "$PDF_FILE" 2>/dev/null | grep "Pages:" | awk '{print $2}' || echo "?")
        echo -e "${GREEN}🎉 SUCCESS! PDF created: $PDF_FILE ($FILE_SIZE, $PAGES pages)${NC}"
    else
        echo -e "${RED}❌ Error: PDF file not created${NC}"
        exit 1
    fi
}

# Function to open PDF (optional)
open_pdf() {
    echo ""
    read -p "Would you like to open the PDF? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${BLUE}📖 Opening PDF...${NC}"
        
        # Try different PDF viewers
        if command -v xdg-open &> /dev/null; then
            xdg-open "$PDF_FILE" &
        elif command -v open &> /dev/null; then  # macOS
            open "$PDF_FILE" &
        elif command -v evince &> /dev/null; then
            evince "$PDF_FILE" &
        elif command -v okular &> /dev/null; then
            okular "$PDF_FILE" &
        else
            echo -e "${YELLOW}⚠️  Could not find a PDF viewer. Please open $PDF_FILE manually.${NC}"
        fi
    fi
}

# Main script logic
main() {
    # Handle command line arguments
    if [ "$1" = "clean" ]; then
        clean_aux_files
        if [ "$2" != "build" ]; then
            exit 0
        fi
    fi
    
    # Build process
    check_requirements
    build_pdf
    
    # Optional cleanup
    echo ""
    read -p "Clean up auxiliary files? (Y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        clean_aux_files
    fi
    
    # Optional PDF opening
    open_pdf
    
    echo ""
    echo -e "${GREEN}🚀 All done! Your presentation is ready for the hackathon!${NC}"
    echo -e "📁 File: $(pwd)/$PDF_FILE"
}

# Handle script interruption
trap 'echo -e "\n${YELLOW}⚠️  Build interrupted${NC}"; exit 1' INT TERM

# Run main function
main "$@"

```

```shellscript
#!/bin/bash

# Build script for MCP presentation
# Usage: ./build_presentation.sh [clean|help]

# Function to show usage
show_usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  help, -h, --help    Show this help message"
    echo "  clean              Clean auxiliary files only"
    echo "  clean build        Clean auxiliary files and build PDF"
    echo ""
    echo "Examples:"
    echo "  $0                 Build the PDF presentation"
    echo "  $0 clean           Clean auxiliary files only"
    echo "  $0 clean build     Clean first, then build"
    echo ""
}

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
TEX_FILE="mcp_presentation.tex"
PDF_FILE="mcp_presentation.pdf"
LOG_FILE="mcp_presentation.log"

echo -e "${BLUE}🎯 MCP Presentation Build Script${NC}"
echo "=================================="

# Function to clean auxiliary files
clean_aux_files() {
    echo -e "${YELLOW}🧹 Cleaning auxiliary files...${NC}"
    rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz
    echo -e "${GREEN}✅ Auxiliary files cleaned${NC}"
}

# Function to check requirements
check_requirements() {
    echo -e "${BLUE}🔍 Checking requirements...${NC}"
    
    if ! command -v pdflatex &> /dev/null; then
        echo -e "${RED}❌ Error: pdflatex not found!${NC}"
        echo "Please install LaTeX (e.g., texlive-latex-base, texlive-latex-extra)"
        echo "Ubuntu/Debian: sudo apt-get install texlive-latex-base texlive-latex-extra"
        echo "macOS: brew install mactex"
        exit 1
    fi
    
    if [ ! -f "$TEX_FILE" ]; then
        echo -e "${RED}❌ Error: $TEX_FILE not found!${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Requirements check passed${NC}"
}

# Function to build PDF
build_pdf() {
    echo -e "${BLUE}🔨 Building PDF presentation...${NC}"
    echo "Input file: $TEX_FILE"
    echo "Output file: $PDF_FILE"
    echo ""
    
    # First pass
    echo -e "${YELLOW}📝 Running pdflatex (first pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ First pass completed${NC}"
    else
        echo -e "${RED}❌ First pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Second pass (for references, table of contents, etc.)
    echo -e "${YELLOW}📝 Running pdflatex (second pass)...${NC}"
    if pdflatex -interaction=nonstopmode "$TEX_FILE" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Second pass completed${NC}"
    else
        echo -e "${RED}❌ Second pass failed! Check $LOG_FILE for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "$LOG_FILE"
        exit 1
    fi
    
    # Check if PDF was created
    if [ -f "$PDF_FILE" ]; then
        FILE_SIZE=$(du -h "$PDF_FILE" | cut -f1)
        PAGES=$(pdfinfo "$PDF_FILE" 2>/dev/null | grep "Pages:" | awk '{print $2}' || echo "?")
        echo -e "${GREEN}🎉 SUCCESS! PDF created: $PDF_FILE ($FILE_SIZE, $PAGES pages)${NC}"
    else
        echo -e "${RED}❌ Error: PDF file not created${NC}"
        exit 1
    fi
}

# Function to open PDF (optional)
open_pdf() {
    echo ""
    read -p "Would you like to open the PDF? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${BLUE}📖 Opening PDF...${NC}"
        
        # Try different PDF viewers
        if command -v xdg-open &> /dev/null; then
            xdg-open "$PDF_FILE" &
        elif command -v open &> /dev/null; then  # macOS
            open "$PDF_FILE" &
        elif command -v evince &> /dev/null; then
            evince "$PDF_FILE" &
        elif command -v okular &> /dev/null; then
            okular "$PDF_FILE" &
        else
            echo -e "${YELLOW}⚠️  Could not find a PDF viewer. Please open $PDF_FILE manually.${NC}"
        fi
    fi
}

# Main script logic
main() {
    # Handle command line arguments
    case "$1" in
        "help"|"-h"|"--help")
            show_usage
            exit 0
            ;;
        "clean")
            clean_aux_files
            if [ "$2" != "build" ]; then
                exit 0
            fi
            ;;
    esac
    
    # Build process
    check_requirements
    build_pdf
    
    # Optional cleanup
    echo ""
    read -p "Clean up auxiliary files? (Y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        clean_aux_files
    fi
    
    # Optional PDF opening
    open_pdf
    
    echo ""
    echo -e "${GREEN}🚀 All done! Your presentation is ready for the hackathon!${NC}"
    echo -e "📁 File: $(pwd)/$PDF_FILE"
}

# Handle script interruption
trap 'echo -e "\n${YELLOW}⚠️  Build interrupted${NC}"; exit 1' INT TERM

# Run main function
main "$@"

```

```markdown
## 🚀 Building the Presentation:

### Easy Way (Recommended)
```bash
# Use the provided build script
./build_presentation.sh

# Or get help on options
./build_presentation.sh --help

# Clean auxiliary files first, then build
./build_presentation.sh clean build
```

### Manual Way
```bash
# Compile the LaTeX manually
pdflatex mcp_presentation.tex
pdflatex mcp_presentation.tex  # Run twice for references

# Or use your preferred LaTeX editor (Overleaf, TeXworks, etc.)
```

**Requirements:** LaTeX distribution (texlive-latex-base, texlive-latex-extra on Ubuntu/Debian)
```

```markdown
# Random Quote MCP Server

## 🎯 Hackathon Example: Your First MCP Server

Welcome to your first Model Context Protocol (MCP) server example! This project demonstrates how to build and integrate custom tools that AI assistants can use.

**Perfect for:** Beginners to experts learning MCP fundamentals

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

## Usage

### Step 2: Test the Server
```bash
# Test the quote backend directly
python quotes_backend.py

# Test the MCP server
python test_server.py
```

### Step 3: Integrate with Cursor

1. **Find your Cursor MCP config file:**
   - **Linux/Mac**: `~/.cursor/mcp.json`  
   - **Windows**: `%APPDATA%\Cursor\mcp.json`

2. **Create or update the config file:**
```json
{
  "mcpServers": {
    "quote-server": {
      "command": "python3",
      "args": ["/ABSOLUTE/PATH/TO/MCPtrials/run_server.py"],
      "env": {}
    }
  }
}
```

⚠️ **Important**: Use the absolute path to `run_server.py` in your system!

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

```

Perfect! I've created a comprehensive shell script for building your LaTeX presentation. Here's what you now have:

## 🎯 **New Files Created:**

### 📜 `build_presentation.sh` - Smart Build Script
- **Executable and ready to use** (`chmod +x` applied)
- **Colored output** with progress indicators
- **Two-pass compilation** for proper LaTeX references
- **Error handling** with detailed log checking
- **Requirement validation** (checks for LaTeX installation)
- **Interactive cleanup** and PDF opening options

### 🎨 `mcp_presentation.tex` - Complete LaTeX Beamer Presentation
- **26 pages** covering all your requested topics
- **FontAwesome-free** (works on systems without extra packages)
- **Professional theme** with clear diagrams and code examples

## 🚀 **Usage Examples:**

```bash
# Build the presentation (easiest way)
./build_presentation.sh

# Get help and see all options  
./build_presentation.sh --help

# Clean auxiliary files only
./build_presentation.sh clean

# Clean first, then build
./build_presentation.sh clean build
```

## ✨ **Script Features:**

- 🔍 **Pre-flight checks**: Validates LaTeX installation and source files
- 🎨 **Visual feedback**: Color-coded progress and status messages
- 🔧 **Two-pass compilation**: Ensures proper references and TOC
- 📁 **Smart cleanup**: Removes .aux, .log, .nav, .out files automatically  
- 📖 **Auto-open**: Detects and opens PDF with system viewer
- 🛡️ **Error handling**: Clear error messages with log excerpts
- 📊 **Success reporting**: Shows file size and page count

## 📋 **Updated Documentation:**
Your README now includes a complete section about the presentation with build instructions, making it hackathon-ready for participants of all skill levels.

The presentation successfully compiles to a **220KB PDF with 26 slides** covering everything from MCP basics to advanced integration patterns. Your hackathon participants will have everything they need! 🎉

```shellscript
# Build the presentation (easiest way)
./build_presentation.sh

# Get help and see all options  
./build_presentation.sh --help

# Clean auxiliary files only
./build_presentation.sh clean

# Clean first, then build
./build_presentation.sh clean build
```

