"""
Performance and load tests for the MCP Quote Server.
"""
import pytest
import time
import asyncio
from concurrent.futures import ThreadPoolExecutor
from quotes_backend import QuotesBackend


class TestPerformance:
    """Performance tests for quote backend."""
    
    def test_quote_retrieval_performance(self, quotes_backend):
        """Test that quote retrieval is reasonably fast."""
        start_time = time.time()
        
        # Get 100 random quotes
        for _ in range(100):
            quotes_backend.get_random_quote()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Should complete within reasonable time (adjust threshold as needed)
        assert duration < 1.0, f"Quote retrieval took {duration:.2f} seconds for 100 quotes"
    
    def test_quote_of_the_day_caching(self, quotes_backend):
        """Test that quote of the day uses consistent seeding (performance impact)."""
        # Multiple calls should be fast due to consistent seeding
        start_time = time.time()
        
        quotes = []
        for _ in range(50):
            quote = quotes_backend.get_quote_of_the_day()
            quotes.append(quote)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # All quotes should be identical (same day)
        first_quote = quotes[0]
        for quote in quotes:
            assert quote['text'] == first_quote['text']
            assert quote['quote_id'] == first_quote['quote_id']
        
        # Should be reasonably fast
        assert duration < 0.5, f"Quote of the day took {duration:.2f} seconds for 50 calls"
    
    def test_category_filtering_performance(self, quotes_backend):
        """Test performance of category filtering."""
        categories = quotes_backend.get_available_categories()
        
        start_time = time.time()
        
        # Test filtering for each category
        for category in categories:
            for _ in range(10):
                quote = quotes_backend.get_random_quote(category)
                assert quote['category'] == category
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Should complete filtering operations quickly
        expected_operations = len(categories) * 10
        assert duration < 1.0, f"Category filtering took {duration:.2f} seconds for {expected_operations} operations"
    
    @pytest.mark.slow
    def test_concurrent_quote_access(self, quotes_backend):
        """Test concurrent access to quote backend."""
        def get_quotes(n):
            quotes = []
            for _ in range(n):
                quotes.append(quotes_backend.get_random_quote())
            return quotes
        
        start_time = time.time()
        
        # Run concurrent quote retrievals
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(get_quotes, 20) for _ in range(10)]
            results = [future.result() for future in futures]
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Verify all results are valid
        total_quotes = sum(len(result) for result in results)
        assert total_quotes == 200  # 10 threads * 20 quotes each
        
        # Should handle concurrent access reasonably well
        assert duration < 2.0, f"Concurrent access took {duration:.2f} seconds"
    
    def test_memory_usage_stability(self, quotes_backend):
        """Test that repeated operations don't cause memory leaks."""
        import gc
        
        # Force garbage collection before test
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Perform many operations
        for _ in range(1000):
            quotes_backend.get_random_quote()
            quotes_backend.get_quote_of_the_day()
            quotes_backend.get_available_categories()
            quotes_backend.get_quote_count()
        
        # Force garbage collection after test
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Object count should not increase significantly
        object_increase = final_objects - initial_objects
        assert object_increase < 100, f"Memory usage increased by {object_increase} objects"


class TestScalability:
    """Tests for scalability concerns."""
    
    def test_large_quote_collection(self):
        """Test backend performance with larger quote collection."""
        from quotes_backend import Quote
        
        backend = QuotesBackend()
        
        # Add many more quotes
        additional_quotes = []
        for i in range(1000):
            quote = Quote(f"Test quote {i}", f"Author {i}", f"category_{i % 10}")
            additional_quotes.append(quote)
        
        backend.quotes.extend(additional_quotes)
        
        start_time = time.time()
        
        # Test operations with large collection
        backend.get_random_quote()
        backend.get_quote_of_the_day()
        categories = backend.get_available_categories()
        count = backend.get_quote_count()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Verify results
        assert count > 1000
        assert len(categories) >= 10
        
        # Should still be fast even with large collection
        assert duration < 0.1, f"Large collection operations took {duration:.2f} seconds"
    
    @pytest.mark.slow
    def test_stress_random_quotes(self, quotes_backend):
        """Stress test for random quote generation."""
        quotes_seen = set()
        
        # Generate many quotes and track uniqueness
        for _ in range(10000):
            quote = quotes_backend.get_random_quote()
            quote_signature = (quote['text'], quote['author'])
            quotes_seen.add(quote_signature)
        
        # Should see all available quotes multiple times
        total_available = quotes_backend.get_quote_count()
        assert len(quotes_seen) <= total_available
        
        # Should see a good distribution (at least 50% of available quotes)
        assert len(quotes_seen) >= total_available * 0.5
