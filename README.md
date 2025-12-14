# Persian Calendar Feed

A Python script that generates an iCalendar (.ics) file with Persian/Jalali calendar dates for easy import into calendar applications.

## Description

This tool creates a calendar feed that displays Persian (Jalali) calendar dates alongside Gregorian dates. Each day is represented as a calendar event showing the Persian date in both written format (e.g., "15 فروردین 1403") and numeric format (e.g., "1403/01/15").

## Features

- Generates calendar events for multiple years
- Converts Gregorian dates to Persian/Jalali dates
- Creates an iCalendar (.ics) file compatible with most calendar applications
- Events are marked as transparent (don't block time)

## Requirements

- Python 3.x
- `jdatetime` library

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script:

```bash
python generate.py
```

The script will generate a file named `persian-dates.ics` containing all the calendar events.

## Configuration

You can modify the following constants in `generate.py`:

- `START_YEAR`: The starting year for the calendar (default: 2024)
- `YEARS_AHEAD`: Number of years to generate (default: 5)
- `OUTPUT_FILE`: Name of the output .ics file (default: "persian-dates.ics")

## Importing the Calendar

After generating the `.ics` file, you can import it into various calendar applications:

- **Google Calendar**: Settings → Import & export → Select file → Import
- **Apple Calendar**: File → Import → Select the .ics file
- **Outlook**: File → Open & Export → Import/Export → Import an iCalendar file
- **Other calendar apps**: Most support importing .ics files

## License

This project is open source and available for use.

