from datetime import date, timedelta
import jdatetime

START_YEAR = 2024
YEARS_AHEAD = 5
OUTPUT_FILE = "persian-dates.ics"

def generate():
    events = []
    uid_domain = "persian-dates.github.io"

    start = date(START_YEAR, 1, 1)
    end = date(START_YEAR + YEARS_AHEAD, 12, 31)

    current = start
    while current <= end:
        j = jdatetime.date.fromgregorian(date=current)

        uid = f"{current.isoformat()}@{uid_domain}"

        event = f"""BEGIN:VEVENT
UID:{uid}
DTSTAMP:{current.strftime('%Y%m%d')}T000000Z
DTSTART;VALUE=DATE:{current.strftime('%Y%m%d')}
DTEND;VALUE=DATE:{(current + timedelta(days=1)).strftime('%Y%m%d')}
SUMMARY:{j.day} {j.strftime('%B')} {j.year}
DESCRIPTION:{j.year}/{j.month:02}/{j.day:02}
TRANSP:TRANSPARENT
END:VEVENT
"""
        events.append(event)
        current += timedelta(days=1)

    calendar = f"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Persian Dates//Jalali Calendar//EN
CALSCALE:GREGORIAN
METHOD:PUBLISH
{''.join(events)}
END:VCALENDAR
"""

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(calendar)
    
    print(f"Generated {len(events)} events and saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate()