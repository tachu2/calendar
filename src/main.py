import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from auth import build_service
from calendar_client import fetch_events_from_calendars, list_calendars
from formatters import ics_formatter, csv_formatter, list_formatter

REQUIRED_KEYS = ["CALENDAR_NAME", "PERIOD_START", "PERIOD_END", "OUTPUT_FORMAT"]


def cmd_list_calendars():
    service = build_service()
    calendars = list_calendars(service)
    print(f"{len(calendars)} 件のカレンダーが見つかりました:")
    for name in sorted(calendars):
        print(f"  - {name}")


def main():
    if "--list-calendars" in sys.argv:
        cmd_list_calendars()
        return

    load_dotenv("config.env")

    missing = [k for k in REQUIRED_KEYS if not os.getenv(k)]
    if missing:
        print(f"エラー: config.env に次のキーが見つかりません: {', '.join(missing)}")
        sys.exit(1)

    calendar_names = [n.strip() for n in os.environ["CALENDAR_NAME"].split(",")]
    period_start = os.environ["PERIOD_START"]
    period_end = os.environ["PERIOD_END"]
    formats = [f.strip().lower() for f in os.environ["OUTPUT_FORMAT"].split(",")]
    output_dir = Path(os.getenv("OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"カレンダー: {', '.join(calendar_names)}")
    print(f"期間: {period_start} 〜 {period_end}")
    print(f"出力形式: {', '.join(formats)}")

    service = build_service()
    events = fetch_events_from_calendars(service, calendar_names, period_start, period_end)
    print(f"合計 {len(events)} 件の予定を取得しました")

    stem = f"events_{period_start}_{period_end}"
    for fmt in formats:
        if fmt == "ics":
            ics_formatter.write(events, output_dir / f"{stem}.ics")
        elif fmt == "csv":
            csv_formatter.write(events, output_dir / f"{stem}.csv")
        elif fmt == "list":
            list_formatter.write(events, output_dir / f"{stem}.md")
        else:
            print(f"警告: 不明な出力形式 '{fmt}' をスキップします (ics / csv / list)")


if __name__ == "__main__":
    main()
