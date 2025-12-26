"""
Generate dates for every Tuesday and Friday of a given month.

This script generates movie club session dates (Tuesdays and Fridays)
for a specified month and year, or for the current/remaining period.
"""

import calendar
from datetime import date, datetime
from typing import Optional

import typer


app = typer.Typer()


def get_tuesdays_and_fridays(year: int, month: int) -> list[date]:
    """
    Get all Tuesdays and Fridays for a given month.

    Args:
        year: The year (e.g., 2025)
        month: The month (1-12)

    Returns:
        A list of date objects for all Tuesdays and Fridays in the month,
        sorted chronologically.
    """
    dates: list[date] = []

    # Get the number of days in the month
    _, num_days = calendar.monthrange(year, month)

    # Iterate through all days of the month
    for day in range(1, num_days + 1):
        current_date = date(year, month, day)
        # weekday() returns 0-6 where Monday=0, Tuesday=1, Friday=4
        if current_date.weekday() in (1, 4):  # Tuesday or Friday
            dates.append(current_date)

    return dates


def get_all_dates_from_month(
    year: int,
    start_month: int,
    end_month: int = 12
) -> list[date]:
    """
    Get all Tuesdays and Fridays from a range of months.

    Args:
        year: The year (e.g., 2025)
        start_month: The starting month (1-12)
        end_month: The ending month (1-12), defaults to December

    Returns:
        A list of date objects for all Tuesdays and Fridays in the
        specified month range, sorted chronologically.
    """
    all_dates: list[date] = []

    for month in range(start_month, end_month + 1):
        all_dates.extend(get_tuesdays_and_fridays(year, month))

    return all_dates


@app.command()
def main(
    month: Optional[int] = typer.Option(
        None,
        "--month",
        "-m",
        help="Month (1-12). If not provided, uses current month.",
        min=1,
        max=12,
    ),
    year: Optional[int] = typer.Option(
        None,
        "--year",
        "-y",
        help="Year (e.g., 2025). If not provided, uses current year.",
    ),
) -> None:
    """
    Generate dates for every Tuesday and Friday.

    Generates movie club session dates based on the provided month and year.
    Dates are printed in ISO 8601 format (YYYY-MM-DD).

    Examples:
        - No arguments: Show current month's dates
        - -m 3: Show March dates for current year
        - -y 2025: Show all dates from current month onwards in 2025
        - -m 3 -y 2025: Show March 2025 dates
    """
    today = datetime.now().date()
    current_year = today.year
    current_month = today.month

    dates_to_print: list[date] = []

    # Determine behavior based on provided arguments
    if month is None and year is None:
        # No arguments: show current month and year
        dates_to_print = get_tuesdays_and_fridays(current_year, current_month)

    elif month is not None and year is None:
        # Month only: use current year
        dates_to_print = get_tuesdays_and_fridays(current_year, month)

    elif month is None and year is not None:
        # Year only: show all dates from current month onwards
        if year == current_year:
            # For current year, start from current month
            dates_to_print = get_all_dates_from_month(year, current_month)
        else:
            # For other years, start from January
            dates_to_print = get_all_dates_from_month(year, 1)

    else:
        # Both month and year provided
        dates_to_print = get_tuesdays_and_fridays(year, month)

    # Print all dates in ISO 8601 format
    for movie_date in dates_to_print:
        print(movie_date.isoformat())


if __name__ == "__main__":
    app()
