from datetime import datetime
from zoneinfo import ZoneInfo


def day_key(value, time_zone):
    date = value if isinstance(value, datetime) else datetime.fromisoformat(value.replace("Z", "+00:00"))
    return date.astimezone(ZoneInfo(time_zone)).date().isoformat()


def group_by_day(events, time_zone):
    groups = {}

    for event in events:
        key = day_key(event["at"], time_zone)
        groups.setdefault(key, []).append(event)

    return groups
