import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from auth import build_service
from calendar_client import get_calendar_id, fetch_events
from formatters import ics_formatter, csv_formatter, list_formatter

REQUIRED_KEYS = ["CALENDAR_NAME", "PERIOD_START", "PERIOD_END", "OUTPUT_FORMAT"]


def main():
    load_dotenv("config.env")

    missing = [k for k in REQUIRED_KEYS if not os.getenv(k)]
    if missing:
        print(f"エラー: config.env に次のキーが見つかりません: {', '.join(missing)}")
        sys.exit(1)

    calendar_name = os.environ["CALENDAR_NAME"]
    period_start = os.environ["PERIOD_START"]
    period_end = os.environ["PERIOD_END"]
    formats = [f.strip().lower() for f in os.environ["OUTPUT_FORMAT"].split(",")]
    output_dir = Path(os.getenv("OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"カレンダー: {calendar_name}")
    print(f"期間: {period_start} 〜 {period_end}")
    print(f"出力形式: {', '.join(formats)}")

    service = build_service()
    calendar_id = get_calendar_id(service, calendar_name)
    events = fetch_events(service, calendar_id, period_start, period_end)
    print(f"{len(events)} 件の予定を取得しました")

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
