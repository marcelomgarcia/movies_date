# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python CLI tool that generates dates for a movie club that meets every Tuesday and Friday of the month. The project is in early development stage with the main functionality not yet implemented.

## Development Environment

- **Python Version**: 3.11+ (specified in pyproject.toml:6)
- **Package Manager**: UV (uv.lock present)
- **Linter**: Ruff (configured in dev dependencies)

## Common Commands

```bash
# Install dependencies (including dev dependencies)
uv sync --dev

# Run the application
python main.py

# Lint code
ruff check .

# Format code
ruff format .
```

## Architecture

### Current State
The application currently consists of a single entry point (main.py:1) with placeholder functionality.

### Planned Features (from PLAN.md)
The application will:
- Generate lists of Tuesdays and Fridays for a given month
- Accept optional `-m/--month` and `-y/--year` command-line parameters
- Use the [typer](https://typer.tiangolo.com/) library for CLI argument parsing
- Output dates in ISO 8601 format (YYYY-MM-DD)

### Command-Line Behavior
- No arguments: Show current month's dates
- Month only: Use current year
- Year only: Show all Tuesdays and Fridays for the rest of the year
- Both: Show dates for specified month/year

## Key Implementation Notes

- The project will use typer for CLI handling (not yet implemented, needs to be added to dependencies in pyproject.toml:7)
- Date generation logic should support the flexible argument combinations described above
- Output format is strictly ISO 8601 (YYYY-MM-DD)

## Coding Style

**Keep code simple and straightforward.** This project prioritizes:
- Clear, readable Python code over clever abstractions
- Standard library solutions when possible
- Minimal dependencies beyond what's necessary (typer for CLI)
- Straightforward logic that's easy to understand and maintain
