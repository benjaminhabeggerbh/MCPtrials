"""
Pytest configuration and shared fixtures for MCP Quote Server tests.
"""
import pytest
import asyncio
import sys
import os
from datetime import datetime
from unittest.mock import Mock, patch
from typing import Dict, Any

# Add the parent directory to the Python path to import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from quotes_backend import QuotesBackend, Quote
from mcp_quote_server import QuoteMCPServer, app


@pytest.fixture
def sample_quotes():
    """Fixture providing sample quotes for testing."""
    return [
        Quote("Test quote 1", "Test Author 1", "programming"),
        Quote("Test quote 2", "Test Author 2", "life"),
        Quote("Test quote 3", "Test Author 3", "programming"),
        Quote("Test quote 4", "Test Author 4", "humor"),
        Quote("Test quote 5", "Test Author 5", "wisdom")
    ]


@pytest.fixture
def quotes_backend(sample_quotes):
    """Fixture providing a QuotesBackend instance with test data."""
    backend = QuotesBackend()
    backend.quotes = sample_quotes
    return backend


@pytest.fixture
def empty_quotes_backend():
    """Fixture providing an empty QuotesBackend instance."""
    backend = QuotesBackend()
    backend.quotes = []
    return backend


@pytest.fixture
def mcp_server(quotes_backend):
    """Fixture providing a QuoteMCPServer instance with test backend."""
    server = QuoteMCPServer()
    server.quotes_backend = quotes_backend
    return server


@pytest.fixture
def mock_datetime():
    """Fixture providing a mocked datetime for consistent testing."""
    mock_date = datetime(2024, 1, 15, 12, 0, 0)
    with patch('quotes_backend.datetime') as mock_dt:
        mock_dt.now.return_value = mock_date
        mock_dt.now().date.return_value = mock_date.date()
        mock_dt.now().isoformat.return_value = mock_date.isoformat()
        yield mock_dt


@pytest.fixture
def fixed_random():
    """Fixture that provides predictable random behavior."""
    with patch('quotes_backend.random.choice') as mock_choice:
        # Always return the first item for predictable testing
        mock_choice.side_effect = lambda lst: lst[0] if lst else None
        yield mock_choice


@pytest.fixture
def quote_response_schema():
    """Schema for validating quote responses."""
    return {
        "required_keys": {"text", "author", "category"},
        "optional_keys": {"timestamp", "quote_id", "date", "is_quote_of_the_day"}
    }


@pytest.fixture
def category_list():
    """Expected categories for testing."""
    return ["humor", "life", "programming", "wisdom"]


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_stdio():
    """Mock stdin/stdout for testing server runner."""
    mock_stdin = Mock()
    mock_stdout = Mock()
    mock_stdin.buffer = Mock()
    mock_stdout.buffer = Mock()
    return mock_stdin, mock_stdout
