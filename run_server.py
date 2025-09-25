#!/usr/bin/env python3
"""
Convenient script to run the MCP Quote Server with proper error handling and logging.
"""
import asyncio
import logging
import sys
import json
from pathlib import Path
from mcp_quote_server import QuoteMCPServer


def setup_logging():
    """Set up logging configuration."""
    config_file = Path(__file__).parent / "config.json"
    
    # Default logging config
    log_level = logging.INFO
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Load config if available
    if config_file.exists():
        try:
            with open(config_file) as f:
                config = json.load(f)
                log_level = getattr(logging, config.get("logging", {}).get("level", "INFO"))
                log_format = config.get("logging", {}).get("format", log_format)
        except Exception as e:
            print(f"Warning: Could not load config file: {e}", file=sys.stderr)
    
    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stderr)  # Log to stderr to keep stdout clean for MCP
        ]
    )


async def main():
    """Main entry point with error handling."""
    setup_logging()
    logger = logging.getLogger("quote-server-runner")
    
    try:
        logger.info("Starting MCP Quote Server...")
        
        server = QuoteMCPServer()
        logger.info("Server initialized successfully")
        
        # Run with stdio transport
        logger.info("Starting server with stdio transport")
        await server.run(sys.stdin.buffer, sys.stdout.buffer)
        
    except KeyboardInterrupt:
        logger.info("Server shutdown requested by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer stopped by user", file=sys.stderr)
        sys.exit(0)
