Dates for the Movies
====================

Generate the dates for every Tuesday and Friday of the month where we have our movie club sessions.

# Plan

1. For a given month, generate a list of all Tuesdays and Fridays.
1. Print the list of dates in the format "YYYY-MM-DD" (ISO 8601.)

# Requirements

1. The month and year is read from the command line.
1. Both month and year are **optionals**:
    1. If none is supplied assume current month and year.
    1. If month is supplied, assume current year.
    1. If only year is supplied assume all Tuesdays and Fridays for the rest of the year.
1. Use the library [typer](https://typer.tiangolo.com/) for processing the command line parameters.

## Command Line

1. Month: `-m` or `--month`
1. Year: `-y` or `--year`

