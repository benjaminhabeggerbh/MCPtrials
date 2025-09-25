#!/usr/bin/env python3
"""
Quick demo showing different quotes from our collection.
"""
from quotes_backend import QuotesBackend
from pathlib import Path
import random

def demo_quotes():
    """Show off the quote collection with some examples."""
    backend = QuotesBackend()
    
    print("🎭 MCP Quote Server - Live Demo")
    print("=" * 50)
    
    # Show quote of the day
    print("📅 QUOTE OF THE DAY:")
    daily_quote = backend.get_quote_of_the_day()
    print(f'   "{daily_quote["text"]}"')
    print(f'   — {daily_quote["author"]} ({daily_quote["category"]})')
    print()
    
    # Show random quotes from different categories
    categories = backend.get_available_categories()
    print("🎲 RANDOM QUOTES BY CATEGORY:")
    
    for category in categories:
        quote = backend.get_random_quote(category)
        print(f"\n📂 {category.upper()}:")
        print(f'   "{quote["text"]}"')
        print(f'   — {quote["author"]}')
    
    print()
    print("📊 COLLECTION STATS:")
    print(f"   • Total quotes: {backend.get_quote_count()}")
    print(f"   • Categories: {len(categories)}")
    print(f"   • Categories: {', '.join(categories)}")
    
    print()
    print("🚀 MCP SERVER READY!")
    print("   To use with an AI assistant:")
    print('   Add to your MCP client config:')
    print('   {')
    print('     "quote-server": {')
    print('       "command": "python",')
    print(f'       "args": ["{Path(__file__).parent.absolute() / "run_server.py"}"]')
    print('     }')
    print('   }')

if __name__ == "__main__":
    demo_quotes()
