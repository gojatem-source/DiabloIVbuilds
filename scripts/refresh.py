#!/usr/bin/env python3
"""Daily coverage re-check for the Diablo 4 builds board.

Honest by design:
- Fetches each of the three tier-list pages separately, with one retry.
- Counts distinct links on each page that point to that source's OWN
  build/guide pages (same-domain /builds/ or guide links found on the
  tier-list page itself). It never invents a build name, tier or URL.
- GATE: all three sources must return at least 1 such link, otherwise
  the script exits non-zero WITHOUT touching builds.json, so the
  previous verified snapshot stays live and no stale timestamp is
  published. A missing source is reported in the workflow log and in
  last-check.json, which is always written. Known limitation, recorded
  honestly: Mobalytics returns HTTP 403 to plain fetches, so the gate
  will fail while that block stands; the previous snapshot is then kept
  and the failure stays visible in last-check.json instead of being
  papered over.
- On a pass, only the coverage/last_verified fields of builds.json are
  refreshed. The human-verified build records are preserved: tier
  letters and guide details cannot be reliably re-extracted from these
  JS-heavy pages in Actions, so this script does not re-extract them.

Requires only the Python standard library. No secrets are used.
"""
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone

SOURCES = [
    {
        "name": "Mobalytics",
        "url": "https://mobalytics.gg/diablo-4/tier-list",
        # Absolute or root-relative links to a build guide page.
        "link_pattern": re.compile(
            r'(?:https://mobalytics\.gg)?/diablo-4/builds/[A-Za-z0-9\-_/]+'
        ),
    },
    {
        "name": "D4Builds",
        "url": "https://d4builds.gg/",
        "link_pattern": re.compile(
            r'(?:https://d4builds\.gg)?/builds/[A-Za-z0-9\-_/]+'
        ),
    },
    {
        "name": "Maxroll",
        "url": "https://maxroll.gg/d4/tierlists",
        "link_pattern": re.compile(
            r'(?:https://maxroll\.gg)?/d4/(?:build-guides|builds)/[A-Za-z0-9\-_/]+'
        ),
    },
]

HEADERS = {"User-Agent": "diablo-4-builds-board-coverage-check/1.0"}


def fetch(url, attempt):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def count_for(source):
    last_error = None
    for attempt in (1, 2):
        try:
            html = fetch(source["url"], attempt)
        except Exception as exc:  # noqa: BLE001 - record and retry once
            last_error = exc
            time.sleep(5)
            continue
        links = set(source["link_pattern"].findall(html))
        # The tier-list page itself is not a build link; patterns above
        # already exclude the bare tier-list URL.
        return len(links), None
    return 0, f"fetch failed twice: {last_error}"


def main():
    counts = {}
    statuses = {}
    problems = []
    for source in SOURCES:
        count, error = count_for(source)
        counts[source["name"]] = count
        statuses[source["name"]] = error or "ok"
        print(f"{source['name']}: {count} own build/guide links found on {source['url']}" + (f" ({error})" if error else ""))
        if error:
            problems.append(f"{source['name']}: {error}")
        if count == 0:
            problems.append(f"{source['name']}: 0 verified links (gate not met)")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    check = {
        "checked_at": now,
        "counts": counts,
        "statuses": statuses,
        "gate": "passed" if not problems else "failed",
        "problems": problems,
    }
    with open("last-check.json", "w", encoding="utf-8") as fh:
        json.dump(check, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    if problems:
        print("GATE FAILED — builds.json left untouched:")
        for problem in problems:
            print(" - " + problem)
        return 1

    with open("builds.json", encoding="utf-8") as fh:
        data = json.load(fh)
    data["last_verified"] = now
    data["coverage"]["checked_at"] = now
    data["coverage"]["recheck_counts"] = counts
    data["coverage"]["recheck_note"] = (
        "Daily re-check: each source's tier-list page still returned "
        "own-domain build/guide links. Human-verified build records were "
        "preserved; only the verification timestamp and re-check counts "
        "were updated."
    )
    with open("builds.json", "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"GATE PASSED — builds.json verification timestamp updated to {now}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
