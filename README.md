Dates for the Movies
====================

Generate the dates for every Tuesday and Friday of the month where we have our movie club sessions.

## Installation

Install dependencies using UV:

```bash
uv sync
```

## Usage

Run the script with Python:

```bash
python main.py [OPTIONS]
```

### Options

- `-m, --month INTEGER`: Month (1-12)
- `-y, --year INTEGER`: Year
- `--help`: Show help message

### Examples

**Show current month's dates:**
```bash
python main.py
```

**Show dates for a specific month (current year):**
```bash
python main.py -m 3
```

**Show all dates for a specific year:**
```bash
python main.py -y 2026
```

**Show dates for a specific month and year:**
```bash
python main.py -m 6 -y 2025
```

## Output

Dates are printed in ISO 8601 format (YYYY-MM-DD), one per line.

