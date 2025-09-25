"""
MCP Quote Server - Exposes random quotes functionality as an MCP server.
"""
import asyncio
from typing import Any, Optional
from mcp.server import FastMCP
from quotes_backend import QuotesBackend

# Create the FastMCP server instance
app = FastMCP("quote-server")
quotes_backend = QuotesBackend()

# Tool implementations
@app.tool()
def get_random_quote(category: Optional[str] = None) -> str:
    """Get a random quote, optionally filtered by category"""
    quote = quotes_backend.get_random_quote(category)
    
    result_text = f"**Random Quote**\n\n\"{quote['text']}\"\n\n*— {quote['author']}*\n\n"
    result_text += f"Category: {quote['category']}\n"
    result_text += f"Quote ID: {quote['quote_id']}\n"
    result_text += f"Generated: {quote['timestamp']}"
    
    return result_text

@app.tool()
def get_quote_of_the_day() -> str:
    """Get today's featured quote (consistent throughout the day)"""
    quote = quotes_backend.get_quote_of_the_day()
    
    result_text = f"**Quote of the Day**\n\n\"{quote['text']}\"\n\n*— {quote['author']}*\n\n"
    result_text += f"Category: {quote['category']}\n"
    result_text += f"Date: {quote['date']}\n"
    result_text += f"Quote ID: {quote['quote_id']}"
    
    return result_text

@app.tool()
def list_categories() -> str:
    """Get all available quote categories"""
    categories = quotes_backend.get_available_categories()
    
    result_text = "**Available Quote Categories:**\n\n"
    result_text += "\n".join(f"• {category}" for category in categories)
    
    return result_text

@app.tool()
def get_stats() -> str:
    """Get statistics about the quote collection"""
    count = quotes_backend.get_quote_count()
    categories = quotes_backend.get_available_categories()
    
    result_text = f"**Quote Collection Statistics:**\n\n"
    result_text += f"• Total quotes: {count}\n"
    result_text += f"• Number of categories: {len(categories)}\n"
    result_text += f"• Categories: {', '.join(categories)}"
    
    return result_text

# Resource implementations
@app.resource("quotes://daily")
def get_daily_resource() -> str:
    """Daily quote resource"""
    quote = quotes_backend.get_quote_of_the_day()
    return f"**Quote of the Day**\n\n\"{quote['text']}\"\n\n*— {quote['author']}*\n\nCategory: {quote['category']}\nDate: {quote['date']}"

@app.resource("quotes://categories")
def get_categories_resource() -> str:
    """Categories list resource"""
    categories = quotes_backend.get_available_categories()
    return f"**Available Categories:**\n\n" + "\n".join(f"• {cat}" for cat in categories)

@app.resource("quotes://stats")
def get_stats_resource() -> str:
    """Statistics resource"""
    count = quotes_backend.get_quote_count()
    categories = quotes_backend.get_available_categories()
    return f"**Quote Collection Statistics:**\n\n• Total quotes: {count}\n• Categories: {len(categories)}\n• Available categories: {', '.join(categories)}"

class QuoteMCPServer:
    """MCP Server for the Random Quotes service."""
    
    def __init__(self):
        self.app = app
        self.quotes_backend = quotes_backend
    
    async def run(self, read_stream, write_stream):
        """Run the MCP server."""
        # Use the modern FastMCP approach
        await app.run_stdio_async()


async def main():
    """Main entry point for the MCP server."""
    # Run with stdio transport using the modern FastMCP approach
    await app.run_stdio_async()


if __name__ == "__main__":
    asyncio.run(main())
