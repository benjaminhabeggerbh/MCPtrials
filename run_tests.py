#!/usr/bin/env python3
"""
Convenience script to run the test suite with various options.
"""
import sys
import subprocess
import argparse
from pathlib import Path


def run_tests(test_type="all", coverage=True, verbose=True, output_format="term"):
    """Run tests with specified options."""
    cmd = ["python", "-m", "pytest"]
    
    # Add verbosity
    if verbose:
        cmd.append("-v")
    
    # Add coverage options
    if coverage:
        cmd.extend([
            "--cov=.",
            "--cov-exclude=tests/*",
            f"--cov-report={output_format}",
        ])
        if output_format == "html":
            cmd.append("--cov-report=html:htmlcov")
    
    # Select test type
    if test_type == "unit":
        cmd.extend(["-m", "not slow and not integration"])
    elif test_type == "integration":
        cmd.extend(["-m", "integration"])
    elif test_type == "performance":
        cmd.extend(["-m", "slow"])
        cmd.append("tests/test_performance.py")
    elif test_type == "fast":
        cmd.extend(["-m", "not slow"])
    
    # Add test directory
    cmd.append("tests/")
    
    print(f"Running command: {' '.join(cmd)}")
    return subprocess.run(cmd)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Run MCP Quote Server tests")
    parser.add_argument(
        "--type", "-t",
        choices=["all", "unit", "integration", "performance", "fast"],
        default="all",
        help="Type of tests to run"
    )
    parser.add_argument(
        "--no-coverage", "-nc",
        action="store_true",
        help="Disable coverage reporting"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Run tests quietly"
    )
    parser.add_argument(
        "--html", "-html",
        action="store_true",
        help="Generate HTML coverage report"
    )
    
    args = parser.parse_args()
    
    # Determine output format
    output_format = "html" if args.html else "term-missing"
    
    # Run tests
    result = run_tests(
        test_type=args.type,
        coverage=not args.no_coverage,
        verbose=not args.quiet,
        output_format=output_format
    )
    
    # Print results summary
    if result.returncode == 0:
        print("\n✅ All tests passed!")
        if not args.no_coverage and args.html:
            print("📊 Coverage report generated in htmlcov/index.html")
    else:
        print("\n❌ Some tests failed!")
        sys.exit(result.returncode)


if __name__ == "__main__":
    main()
