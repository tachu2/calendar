import sys
from datetime import datetime, timezone


def list_calendars(service) -> dict[str, str]:
    result = service.calendarList().list().execute()
    return {item["summary"]: item["id"] for item in result.get("items", [])}


def get_calendar_id(service, name: str) -> str:
    calendars = list_calendars(service)
    for summary, cal_id in calendars.items():
        if name in summary or summary in name:
            return cal_id

    print(f"エラー: カレンダー '{name}' が見つかりません。")
    print("利用可能なカレンダー:")
    for summary in calendars:
        print(f"  - {summary}")
    sys.exit(1)


def fetch_events(service, calendar_id: str, start: str, end: str) -> list[dict]:
    start_dt = datetime.fromisoformat(start).replace(tzinfo=timezone.utc).isoformat()
    end_dt = datetime.fromisoformat(end).replace(hour=23, minute=59, second=59, tzinfo=timezone.utc).isoformat()

    events: list[dict] = []
    page_token = None
    while True:
        response = (
            service.events()
            .list(
                calendarId=calendar_id,
                timeMin=start_dt,
                timeMax=end_dt,
                singleEvents=True,
                orderBy="startTime",
                pageToken=page_token,
            )
            .execute()
        )
        events.extend(response.get("items", []))
        page_token = response.get("nextPageToken")
        if not page_token:
            break

    return events
