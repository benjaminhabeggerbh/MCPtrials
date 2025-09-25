# MCP Quote Server Test Suite

This directory contains a comprehensive pytest test suite for the MCP Quote Server project.

## Test Structure

```
tests/
├── __init__.py                 # Package initialization
├── conftest.py                 # Pytest fixtures and configuration
├── test_quotes_backend.py      # Unit tests for QuotesBackend class
├── test_mcp_server.py          # Tests for MCP server tools and resources
├── test_server_runner.py       # Integration tests for server runner
├── test_performance.py         # Performance and load tests
└── README.md                   # This file
```

## Running Tests

### Quick Start

```bash
# Install test dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Or use the convenience script
python run_tests.py
```

### Test Categories

**Unit Tests** - Fast, isolated tests:
```bash
pytest -m "not slow and not integration"
# Or: python run_tests.py --type unit
```

**Integration Tests** - Test component interactions:
```bash
pytest -m integration
# Or: python run_tests.py --type integration
```

**Performance Tests** - Slower tests checking performance:
```bash
pytest -m slow
# Or: python run_tests.py --type performance
```

**Fast Tests Only** - Skip slow performance tests:
```bash
pytest -m "not slow"
# Or: python run_tests.py --type fast
```

### Coverage Reports

Generate coverage reports:
```bash
# Terminal report
pytest --cov=. --cov-exclude=tests/* --cov-report=term-missing

# HTML report
pytest --cov=. --cov-exclude=tests/* --cov-report=html:htmlcov
# Or: python run_tests.py --html
```

## Test Fixtures

The `conftest.py` file provides several useful fixtures:

- `sample_quotes`: Test data with 5 sample quotes
- `quotes_backend`: QuotesBackend instance with test data
- `empty_quotes_backend`: Empty QuotesBackend for edge case testing
- `mcp_server`: QuoteMCPServer instance with test backend
- `mock_datetime`: Fixed datetime for consistent testing
- `fixed_random`: Predictable random behavior for testing

## Test Coverage

The test suite covers:

### QuotesBackend (`test_quotes_backend.py`)
- ✅ Quote retrieval (random and daily)
- ✅ Category filtering and validation
- ✅ Data structure validation
- ✅ Edge cases (empty collections, invalid categories)
- ✅ Timestamp and ID generation
- ✅ Quote of the day consistency

### MCP Server (`test_mcp_server.py`)
- ✅ Tool functions (`get_random_quote`, `get_quote_of_the_day`, etc.)
- ✅ Resource endpoints (`quotes://daily`, `quotes://categories`, etc.)
- ✅ Server initialization and configuration
- ✅ Backend integration
- ✅ Error handling

### Server Runner (`test_server_runner.py`)
- ✅ Logging configuration
- ✅ Server startup and error handling
- ✅ Exception handling (KeyboardInterrupt, general exceptions)
- ✅ Integration with existing test server

### Performance (`test_performance.py`)
- ✅ Quote retrieval performance benchmarks
- ✅ Concurrent access testing
- ✅ Memory usage stability
- ✅ Scalability with large quote collections

## Writing New Tests

### Test Naming
- Test files: `test_*.py`
- Test classes: `Test*`
- Test functions: `test_*`

### Test Markers
Use pytest markers to categorize tests:
```python
@pytest.mark.slow
def test_heavy_operation():
    # Long-running test
    pass

@pytest.mark.integration  
def test_component_interaction():
    # Integration test
    pass
```

### Using Fixtures
```python
def test_with_backend(quotes_backend):
    # Use the quotes_backend fixture
    result = quotes_backend.get_random_quote()
    assert "text" in result
```

### Mocking
```python
from unittest.mock import patch

def test_with_mock(quotes_backend):
    with patch.object(quotes_backend, 'get_random_quote') as mock_method:
        mock_method.return_value = {"text": "test", "author": "test"}
        # Test code here
```

## Continuous Integration

The test suite is designed to work well with CI/CD systems:

```yaml
# Example GitHub Actions workflow
- name: Run tests
  run: |
    pip install -r requirements.txt
    pytest --cov=. --cov-report=xml
```

## Test Data

Tests use controlled test data to ensure predictable results:
- Fixed sample quotes for consistent testing
- Mocked datetime for time-dependent tests
- Controlled random behavior for deterministic testing

## Performance Benchmarks

The performance tests establish baseline expectations:
- Quote retrieval: < 1 second for 100 quotes
- Quote of the day: < 0.5 seconds for 50 calls
- Category filtering: < 1 second for all categories
- Concurrent access: < 2 seconds for 10 threads

## Troubleshooting

### Common Issues

**Import Errors**: Ensure you're running tests from the project root:
```bash
cd /path/to/MCPtrials
pytest
```

**Missing Dependencies**: Install all test dependencies:
```bash
pip install -r requirements.txt
```

**Slow Tests**: Skip performance tests during development:
```bash
pytest -m "not slow"
```

### Debug Mode
Run tests with more verbose output:
```bash
pytest -v -s --tb=long
```

## Contributing

When adding new functionality:
1. Write tests first (TDD approach)
2. Ensure good coverage (aim for >90%)
3. Include both positive and negative test cases
4. Add performance tests for new critical paths
5. Update this README if needed

Run the full test suite before committing:
```bash
python run_tests.py --type all --html
```
