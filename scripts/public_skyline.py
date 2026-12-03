"""Render a skyline from recent PUBLIC GitHub push events only."""
import datetime as dt
import json
import urllib.request
from pathlib import Path
from collections import Counter

def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=29)
    counts = Counter()
    for page in range(1, 4):
        url = f"https://api.github.com/users/Saad05-coder/events/public?per_page=100&page={page}"
        req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"public-profile-skyline"})
        with urllib.request.urlopen(req, timeout=30) as response:
            events = json.load(response)
        for event in events:
            if event.get("public") is True and event.get("type") == "PushEvent":
                day = dt.date.fromisoformat(event["created_at"][:10])
                if start <= day <= today:
                    counts[day] += 1
        if len(events) < 100:
            break
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="280" viewBox="0 0 900 280"><rect width="900" height="280" rx="18" fill="#0b1425"/>',
             '<g font-family="Arial,sans-serif"><text x="30" y="38" fill="#67e8f9" font-size="23" font-weight="bold">PUBLIC CODING SKYLINE</text><text x="30" y="62" fill="#94a3b8" font-size="14">Recent public push events • 30 days • not total contributions</text>']
    peak = max(1, max(counts.values(), default=0))
    for i in range(30):
        day = start + dt.timedelta(days=i)
        n = counts[day]
        x = 30 + i * 28
        h = 3 + round(110*n/peak)
        y = 225-h
        parts.append(f'<g><title>{day}: {n} public push events</title><path d="M{x} {y}l8 -5 14 0 -8 5z" fill="#67e8f9"/><path d="M{x} {y}h14v{h}h-14z" fill="#155e75"/><path d="M{x+14} {y}l8 -5v{h}l-8 5z" fill="#37306b"/></g>')
    parts.append(f'<text x="30" y="253" fill="#94a3b8" font-size="13">{start} — {today} | {sum(counts.values())} observed public push events | API history may be incomplete</text></g></svg>')
    Path("assets/public-skyline.svg").write_text("".join(parts), encoding="utf-8")

if __name__ == "__main__":
    main()
