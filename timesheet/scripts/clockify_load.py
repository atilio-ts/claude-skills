#!/usr/bin/env python3
"""Load approved timesheet entries into Clockify.

Input file, one tab-separated entry per line (tag names may contain "|"):
YYYY-MM-DD<TAB>HH:MM<TAB>HH:MM<TAB><project name><TAB><tag name or empty><TAB><description>
Dry run by default: validates and prints per-day totals. --apply posts the entries.
"""
import argparse, json, re, sys, urllib.error, urllib.request
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from clockify import API, config, pages, utc  # noqa: E402

MAX_HOURS = 3


def to_utc(day, hm, tz):
    local = datetime.fromisoformat(f"{day}T{hm}")
    local = local.replace(tzinfo=tz) if tz else local.astimezone()
    return local.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(path):
    rows = []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip():
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) != 6:
            sys.exit(f"line {n}: expected 6 tab-separated fields")
        day, start, end, project, tag, desc = (p.strip() for p in parts)
        if not all(re.fullmatch(r"\d{2}:\d{2}", hm) for hm in (start, end)):
            sys.exit(f"line {n}: times must be HH:MM, got '{start}' and '{end}'")
        try:
            date.fromisoformat(day)
            hours = (datetime.fromisoformat(f"{day}T{end}") - datetime.fromisoformat(f"{day}T{start}")).total_seconds() / 3600
        except ValueError as e:
            sys.exit(f"line {n}: invalid date or time: {e}")
        if hours <= 0:
            sys.exit(f"line {n}: end {end} is not after start {start}")
        if hours > MAX_HOURS or (hours * 4) % 1:
            sys.exit(f"line {n}: {hours}h is not a quarter-hour block of at most {MAX_HOURS}h")
        if desc.endswith(".") or not desc:
            sys.exit(f"line {n}: empty description or trailing period")
        rows.append({"day": day, "start": start, "end": end, "project": project, "tag": tag, "desc": desc, "hours": hours})
    if not rows:
        sys.exit("no entries in the file")
    return rows


def check_overlaps(rows):
    by_day = defaultdict(list)
    for r in rows:
        by_day[r["day"]].append(r)
    for day, items in by_day.items():
        items.sort(key=lambda r: r["start"])
        for a, b in zip(items, items[1:]):
            if b["start"] < a["end"]:
                sys.exit(f"{day}: {a['start']}-{a['end']} overlaps {b['start']}-{b['end']}")


def post(cfg, body):
    req = urllib.request.Request(
        f"{API}/workspaces/{cfg['workspace']}/time-entries", data=json.dumps(body).encode(),
        headers={"X-Api-Key": cfg["token"], "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30):
            return None
    except urllib.error.HTTPError as e:
        return f"Clockify API error {e.code}"
    except OSError as e:
        return f"no answer from Clockify ({e}), this entry may have been loaded"


def stop_partial(rows, i, error):
    def show(r):
        return f"  {r['day']} {r['start']}-{r['end']} {r['desc']}"
    print(f"stopped at entry {i + 1} of {len(rows)}: {error}", show(rows[i]), sep="\n")
    print(f"loaded: {i}", *map(show, rows[:i]), sep="\n")
    print(f"not sent: {len(rows) - i - 1}", *map(show, rows[i + 1:]), sep="\n")
    sys.exit("read these days with clockify.py before loading the rest")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    cfg = config()
    rows = parse(args.file)
    check_overlaps(rows)

    projects = {p["name"]: p for p in pages(cfg, "projects", archived="false")}
    tags = {t["name"]: t["id"] for t in pages(cfg, "tags", archived="false")}
    unknown = {r["project"] for r in rows if r["project"] not in projects} | {r["tag"] for r in rows if r["tag"] and r["tag"] not in tags}
    if unknown:
        sys.exit(f"unknown project or tag: {sorted(unknown)}")

    days = sorted({r["day"] for r in rows})
    first, last = date.fromisoformat(days[0]), date.fromisoformat(days[-1])
    existing = [e for e in pages(cfg, f"user/{cfg['user']}/time-entries",
                                 start=utc(first, cfg["tz"]), end=utc(last + timedelta(days=1), cfg["tz"]))]
    taken = {datetime.fromisoformat(e["timeInterval"]["start"].replace("Z", "+00:00")).astimezone(cfg["tz"]).date().isoformat() for e in existing}
    clash = sorted(taken & set(days))
    if clash:
        sys.exit(f"abort: these days already have entries in Clockify: {clash}")

    totals = defaultdict(float)
    for i, r in enumerate(rows):
        totals[r["day"]] += r["hours"]
        if not args.apply:
            continue
        project = projects[r["project"]]
        error = post(cfg, {"start": to_utc(r["day"], r["start"], cfg["tz"]), "end": to_utc(r["day"], r["end"], cfg["tz"]),
                           "description": r["desc"], "projectId": project["id"], "billable": bool(project.get("billable")),
                           "tagIds": [tags[r["tag"]]] if r["tag"] else []})
        if error:
            stop_partial(rows, i, error)

    print("applied" if args.apply else "dry run", f"{len(rows)} entries")
    for day in days:
        print(f"  {day}: {totals[day]:.2f}h")
    print(f"  total: {sum(totals.values()):.2f}h")


if __name__ == "__main__":
    main()
