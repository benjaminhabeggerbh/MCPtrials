#!/bin/bash
# Quick Test Report Generator
# Generates comprehensive HTML test reports for MCP Quote Server

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}🧪 MCP Quote Server - Test Report Generator${NC}"
echo "=================================================="

# Change to script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Create reports directory structure
mkdir -p reports/html
mkdir -p reports/xml
mkdir -p reports/json

echo -e "${BLUE}📊 Generating comprehensive test reports...${NC}"

# Run tests with multiple report formats
python -m pytest \
    --cov=. \
    --cov-report=html:reports/html \
    --cov-report=xml:reports/xml/coverage.xml \
    --cov-report=term-missing \
    --html=reports/html/test_report.html \
    --self-contained-html \
    --junitxml=reports/xml/junit.xml \
    -v \
    tests/

# Generate a summary report
cat > reports/test_summary.md << EOF
# MCP Quote Server - Test Report Summary

Generated on: $(date)

## Test Reports

### Coverage Reports
- **HTML Coverage**: [reports/html/index.html](reports/html/index.html)
- **XML Coverage**: [reports/xml/coverage.xml](reports/xml/coverage.xml)

### Test Results
- **HTML Test Report**: [reports/html/test_report.html](reports/html/test_report.html)
- **JUnit XML**: [reports/xml/junit.xml](reports/xml/junit.xml)

## Quick Access

To view the main coverage report:
\`\`\`bash
# Linux/WSL
xdg-open reports/html/index.html

# macOS  
open reports/html/index.html

# Windows
start reports/html/index.html
\`\`\`

## Test Categories

- **Unit Tests**: Core functionality tests
- **Integration Tests**: Component interaction tests  
- **Performance Tests**: Benchmarks and stress tests

## Files Structure
\`\`\`
reports/
├── html/
│   ├── index.html          # Coverage report
│   └── test_report.html    # Test results
├── xml/
│   ├── coverage.xml        # Coverage data
│   └── junit.xml          # Test results
└── test_summary.md        # This file
\`\`\`
EOF

echo ""
echo -e "${GREEN}✅ Test reports generated successfully!${NC}"
echo ""
echo "📊 Reports available:"
echo "  - Coverage Report: reports/html/index.html"
echo "  - Test Results:    reports/html/test_report.html"
echo "  - Summary:         reports/test_summary.md"
echo ""

# Try to open the main coverage report
if command -v xdg-open &> /dev/null && [ -n "$DISPLAY" ]; then
    echo "Opening coverage report in browser..."
    xdg-open reports/html/index.html
elif command -v open &> /dev/null; then
    echo "Opening coverage report in browser..."
    open reports/html/index.html
else
    echo "To view reports, open: file://$(pwd)/reports/html/index.html"
fi
