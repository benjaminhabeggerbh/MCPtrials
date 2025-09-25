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
TEX_FILE="presentation/mcp_presentation.tex"
PDF_FILE="presentation/mcp_presentation.pdf"
LOG_FILE="presentation/mcp_presentation.log"

echo -e "${BLUE}🎯 MCP Presentation Build Script${NC}"
echo "=================================="

# Function to clean auxiliary files
clean_aux_files() {
    echo -e "${YELLOW}🧹 Cleaning auxiliary files...${NC}"
    rm -f presentation/*.aux presentation/*.log presentation/*.nav presentation/*.out presentation/*.snm presentation/*.toc presentation/*.vrb presentation/*.fls presentation/*.fdb_latexmk presentation/*.synctex.gz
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
    
    # Change to presentation directory for pdflatex
    cd presentation
    
    # First pass
    echo -e "${YELLOW}📝 Running pdflatex (first pass)...${NC}"
    if pdflatex -interaction=nonstopmode "mcp_presentation.tex" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ First pass completed${NC}"
    else
        echo -e "${RED}❌ First pass failed! Check mcp_presentation.log for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "mcp_presentation.log"
        cd ..
        exit 1
    fi
    
    # Second pass (for references, table of contents, etc.)
    echo -e "${YELLOW}📝 Running pdflatex (second pass)...${NC}"
    if pdflatex -interaction=nonstopmode "mcp_presentation.tex" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Second pass completed${NC}"
    else
        echo -e "${RED}❌ Second pass failed! Check mcp_presentation.log for details${NC}"
        echo "Last few lines of the log:"
        tail -20 "mcp_presentation.log"
        cd ..
        exit 1
    fi
    
    # Return to root directory
    cd ..
    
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
