from datetime import datetime
from pathlib import Path


def write(events: list[dict], path: Path) -> None:
    lines = []
    for item in events:
        start_info = item.get("start", {})
        title = item.get("summary", "(タイトルなし)")

        if "date" in start_info:
            label = start_info["date"]
        else:
            dt = datetime.fromisoformat(start_info.get("dateTime", ""))
            label = dt.strftime("%Y-%m-%d %H:%M")

        lines.append(f"- {label} {title}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  LIST: {path}")
