from datetime import datetime
from pathlib import Path


def write(events: list[dict], path: Path) -> None:
    lines = []
    for item in events:
        start_info = item.get("start", {})
        title = item.get("summary", "(タイトルなし)")

        end_info = item.get("end", {})

        if "date" in start_info:
            label = start_info["date"]
        else:
            start_dt = datetime.fromisoformat(start_info.get("dateTime", ""))
            end_dt = datetime.fromisoformat(end_info.get("dateTime", ""))
            label = f"{start_dt.strftime('%Y-%m-%d %H:%M')}–{end_dt.strftime('%H:%M')}"

        lines.append(f"- {label} {title}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  LIST: {path}")
