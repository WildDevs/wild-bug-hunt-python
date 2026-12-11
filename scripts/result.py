from __future__ import annotations

from html import escape

LEVELS = ("easy", "medium", "hard")
LEVEL_LABELS = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}


def _status(entry):
    if not entry:
        return "not started"
    return entry.get("status", "not started")


def _elapsed_ms(entry):
    started = entry.get("startedAt")
    completed = entry.get("completedAt")
    if not started or not completed:
        return None
    try:
        from datetime import datetime

        start = datetime.fromisoformat(started.replace("Z", "+00:00"))
        end = datetime.fromisoformat(completed.replace("Z", "+00:00"))
    except ValueError:
        return None
    return max(0, int((end - start).total_seconds() * 1000))


def format_duration(milliseconds):
    if milliseconds is None:
        return "-"
    seconds = max(0, round(milliseconds / 1000))
    if seconds < 60:
        return f"{seconds}s"
    minutes, remaining = divmod(seconds, 60)
    if minutes < 60:
        return f"{minutes}m {remaining}s"
    hours, minutes = divmod(minutes, 60)
    return f"{hours}h {minutes}m"


def summarize(challenges, state, generated_at):
    rows = []
    for challenge in challenges:
        entry = state.get("challenges", {}).get(challenge["slug"], {})
        rows.append(
            {
                "id": challenge["slug"],
                "title": challenge["title"],
                "level": challenge["level"],
                "status": _status(entry),
                "hintsUsed": int(entry.get("hintsUsed", 0)),
                "attempts": int(entry.get("attempts", 0)),
                "elapsedMs": _elapsed_ms(entry),
            }
        )

    levels = {}
    for level in LEVELS:
        level_rows = [row for row in rows if row["level"] == level]
        levels[level] = {
            "fixed": sum(row["status"] == "passed" for row in level_rows),
            "total": len(level_rows),
        }

    return {
        "schemaVersion": 1,
        "product": "Wild Bug Hunt",
        "generatedAt": generated_at,
        "totals": {
            "challenges": len(rows),
            "fixed": sum(row["status"] == "passed" for row in rows),
            "failed": sum(row["status"] == "failed" for row in rows),
            "notStarted": sum(row["status"] == "not started" for row in rows),
            "hintsUsed": sum(row["hintsUsed"] for row in rows),
        },
        "levels": levels,
        "challenges": rows,
    }


def _level_line(summary):
    return " · ".join(
        f"{LEVEL_LABELS[level]} {summary['levels'][level]['fixed']}/{summary['levels'][level]['total']}"
        for level in LEVELS
    )


def render_markdown(summary):
    rows = "\n".join(
        f"| {row['title']} | {LEVEL_LABELS[row['level']]} | {row['status']} | {row['hintsUsed']} | {format_duration(row['elapsedMs'])} |"
        for row in summary["challenges"]
    )
    return (
        "# Wild Bug Hunt\n\n"
        f"{summary['totals']['fixed']}/{summary['totals']['challenges']} fixed\n\n"
        f"{_level_line(summary)}\n\n"
        f"Hints used: {summary['totals']['hintsUsed']}\n\n"
        "| Challenge | Level | Status | Hints | Time |\n"
        "| --- | --- | --- | --- | --- |\n"
        f"{rows}\n"
    )


def render_share(summary):
    return (
        "Wild Bug Hunt\n"
        f"{summary['totals']['fixed']}/{summary['totals']['challenges']} fixed\n"
        f"{_level_line(summary)}\n"
        f"Hints used: {summary['totals']['hintsUsed']}"
    )


def render_svg(summary):
    fixed = f"{summary['totals']['fixed']}/{summary['totals']['challenges']} fixed"
    detail = _level_line(summary)
    hints = f"Hints used: {summary['totals']['hintsUsed']}"
    label = escape(f"Wild Bug Hunt: {fixed}. {detail}. {hints}.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="640" height="176" viewBox="0 0 640 176" role="img" aria-label="{label}">
  <rect width="640" height="176" rx="14" fill="#0b0b0d"/>
  <rect x="24" y="24" width="592" height="128" rx="10" fill="#111114" stroke="#2a2a31"/>
  <text x="48" y="60" fill="#f4512b" font-family="Arial, Helvetica, sans-serif" font-size="14" font-weight="700" letter-spacing="2">WILD BUG HUNT</text>
  <text x="48" y="106" fill="#f5f5f5" font-family="Arial, Helvetica, sans-serif" font-size="32" font-weight="700">{escape(fixed)}</text>
  <text x="48" y="128" fill="#a4a4ad" font-family="Arial, Helvetica, sans-serif" font-size="13">{escape(detail)}</text>
  <text x="48" y="148" fill="#77777f" font-family="Arial, Helvetica, sans-serif" font-size="11">{escape(hints)}</text>
</svg>
"""
