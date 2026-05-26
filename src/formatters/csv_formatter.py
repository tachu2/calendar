import csv
from datetime import datetime
from pathlib import Path


def write(events: list[dict], path: Path) -> None:
    headers = [
        "Subject", "Start Date", "Start Time", "End Date", "End Time",
        "All Day Event", "Description", "Location",
    ]
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for item in events:
            writer.writerow(_to_row(item))
    print(f"  CSV: {path}")


def _to_row(item: dict) -> dict:
    start_info = item.get("start", {})
    end_info = item.get("end", {})
    all_day = "date" in start_info

    if all_day:
        start_date = start_info["date"]
        start_time = ""
        end_date = end_info["date"]
        end_time = ""
    else:
        start_dt = datetime.fromisoformat(start_info.get("dateTime", ""))
        end_dt = datetime.fromisoformat(end_info.get("dateTime", ""))
        start_date = start_dt.strftime("%m/%d/%Y")
        start_time = start_dt.strftime("%I:%M %p")
        end_date = end_dt.strftime("%m/%d/%Y")
        end_time = end_dt.strftime("%I:%M %p")

    return {
        "Subject": item.get("summary", ""),
        "Start Date": start_date,
        "Start Time": start_time,
        "End Date": end_date,
        "End Time": end_time,
        "All Day Event": "True" if all_day else "False",
        "Description": item.get("description", ""),
        "Location": item.get("location", ""),
    }
