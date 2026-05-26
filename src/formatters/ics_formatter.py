from datetime import date, datetime, timezone
from pathlib import Path

from icalendar import Calendar, Event, vDatetime, vDate


def write(events: list[dict], path: Path) -> None:
    cal = Calendar()
    cal.add("prodid", "-//calendar fetch script//EN")
    cal.add("version", "2.0")

    for item in events:
        event = Event()
        event.add("summary", item.get("summary", "(タイトルなし)"))
        if item.get("description"):
            event.add("description", item["description"])
        if item.get("location"):
            event.add("location", item["location"])

        start_info = item.get("start", {})
        end_info = item.get("end", {})

        if "date" in start_info:
            event.add("dtstart", date.fromisoformat(start_info["date"]))
            event.add("dtend", date.fromisoformat(end_info["date"]))
        else:
            event.add("dtstart", _parse_dt(start_info.get("dateTime", "")))
            event.add("dtend", _parse_dt(end_info.get("dateTime", "")))

        cal.add_component(event)

    path.write_bytes(cal.to_ical())
    print(f"  ICS: {path}")


def _parse_dt(dt_str: str) -> datetime:
    dt = datetime.fromisoformat(dt_str)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt
