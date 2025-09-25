"""
Random Quote Backend - A collection of funny, politically safe quotes.
"""
import random
from typing import Dict, Any
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Quote:
    """Represents a single quote with author and category."""
    text: str
    author: str
    category: str = "general"


class QuotesBackend:
    """Backend service for managing and serving random quotes."""
    
    def __init__(self):
        self.quotes = [
            # Funny programming quotes
            Quote(
                "There are only two hard things in Computer Science: cache invalidation and naming things.",
                "Phil Karlton",
                "programming"
            ),
            Quote(
                "A user interface is like a joke. If you have to explain it, it's not that good.",
                "Martin LeBlanc",
                "programming"
            ),
            Quote(
                "Programming is like writing a book... except if you miss out a single comma on page 126, the whole thing makes no sense.",
                "Unknown",
                "programming"
            ),
            Quote(
                "The best thing about a boolean is even if you are wrong, you are only off by a bit.",
                "Unknown",
                "programming"
            ),
            Quote(
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "Unknown",
                "programming"
            ),
            
            # Life wisdom (funny)
            Quote(
                "I'm not arguing, I'm just explaining why I'm right.",
                "Unknown",
                "life"
            ),
            Quote(
                "The early bird might get the worm, but the second mouse gets the cheese.",
                "Unknown",
                "life"
            ),
            Quote(
                "I haven't lost my mind. I've got a backup somewhere.",
                "Unknown",
                "life"
            ),
            Quote(
                "Common sense is not so common.",
                "Voltaire",
                "wisdom"
            ),
            Quote(
                "The only way to do great work is to love what you do.",
                "Steve Jobs",
                "motivation"
            ),
            
            # Work humor
            Quote(
                "I love deadlines. I like the whooshing sound they make as they fly by.",
                "Douglas Adams",
                "work"
            ),
            Quote(
                "The trouble with having an open mind is that people keep coming along and trying to put things in it.",
                "Terry Pratchett",
                "wisdom"
            ),
            Quote(
                "I find television very educating. Every time somebody turns on the set, I go into the other room and read a book.",
                "Groucho Marx",
                "humor"
            ),
            Quote(
                "You can't have everything. Where would you put it?",
                "George Carlin",
                "humor"
            ),
            Quote(
                "The future is here, it's just not evenly distributed yet.",
                "William Gibson",
                "technology"
            ),
            
            # Motivational but funny
            Quote(
                "Success is going from failure to failure without losing your enthusiasm.",
                "Winston Churchill",
                "motivation"
            ),
            Quote(
                "The difference between genius and stupidity is that genius has its limits.",
                "Albert Einstein",
                "wisdom"
            ),
            Quote(
                "I have not failed. I've just found 10,000 ways that won't work.",
                "Thomas Edison",
                "motivation"
            ),
            Quote(
                "It is better to remain silent at the risk of being thought a fool, than to talk and remove all doubt of it.",
                "Maurice Switzer",
                "wisdom"
            ),
            Quote(
                "The best way to predict the future is to invent it.",
                "Alan Kay",
                "technology"
            )
        ]
    
    def get_random_quote(self, category: str = None) -> Dict[str, Any]:
        """Get a random quote, optionally filtered by category."""
        available_quotes = self.quotes
        
        if category:
            available_quotes = [q for q in self.quotes if q.category.lower() == category.lower()]
            if not available_quotes:
                available_quotes = self.quotes  # Fallback to all quotes
        
        quote = random.choice(available_quotes)
        
        return {
            "text": quote.text,
            "author": quote.author,
            "category": quote.category,
            "timestamp": datetime.now().isoformat(),
            "quote_id": hash(f"{quote.text}{quote.author}") % 10000
        }
    
    def get_quote_of_the_day(self) -> Dict[str, Any]:
        """Get a consistent quote for the current day."""
        # Use current date as seed for consistent daily quote
        today = datetime.now().date()
        random.seed(str(today))
        
        try:
            quote = random.choice(self.quotes)
            return {
                "text": quote.text,
                "author": quote.author,
                "category": quote.category,
                "date": today.isoformat(),
                "quote_id": hash(f"{quote.text}{quote.author}") % 10000,
                "is_quote_of_the_day": True
            }
        finally:
            # Reset random seed
            random.seed()
    
    def get_available_categories(self) -> list[str]:
        """Get list of available quote categories."""
        categories = set(quote.category for quote in self.quotes)
        return sorted(list(categories))
    
    def get_quote_count(self) -> int:
        """Get total number of quotes available."""
        return len(self.quotes)


if __name__ == "__main__":
    # Simple test
    backend = QuotesBackend()
    print("Quote of the Day:")
    print(backend.get_quote_of_the_day())
    print("\nRandom Quote:")
    print(backend.get_random_quote())
    print(f"\nAvailable categories: {backend.get_available_categories()}")
    print(f"Total quotes: {backend.get_quote_count()}")
