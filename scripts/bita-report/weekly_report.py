"""Export aggregate Metrica counts for one closed Moscow calendar week."""
import datetime as dt
import json
import math
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

from daily_report import BASE, GOALS, ReportError, parse_totals, report_url, request_json

MSK = ZoneInfo("Europe/Moscow")


def last_week(now):
    today = now.astimezone(MSK).date()
    monday = today - dt.timedelta(days=today.weekday())
    return (monday - dt.timedelta(days=7)).isoformat(), (monday - dt.timedelta(days=1)).isoformat()


def weekly_url(first, last):
    url = urllib.parse.urlsplit(report_url(first))
    params = dict(urllib.parse.parse_qsl(url.query))
    params["date2"] = last
    return url._replace(query=urllib.parse.urlencode(params)).geturl()


def payload(first, result):
    values = parse_totals(result)
    counters = {
        "Посетителей": BASE[0],
        "Игроков": f'ym:s:goal{GOALS["strike"]}users',
        "Ударов": f'ym:s:goal{GOALS["strike"]}reaches',
        "Визитов": BASE[1],
        "Открыто пачек": f'ym:s:goal{GOALS["pack"]}reaches',
    }
    counts = {}
    for label, key in counters.items():
        number = values[key]
        if isinstance(number, bool) or not math.isfinite(number) or int(number) != number:
            raise ReportError("Unexpected counter value")
        counts[label] = int(number)
    return {"week": first, "source": "fish", "data": {"metrics": counts, "rows": [], "notes": []}}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def deliver(packet, url, key):
    target = urllib.parse.urlsplit(url)
    if target.scheme != "https" or not target.hostname or target.username or not key:
        raise ReportError("Check receiver configuration")
    request = urllib.request.Request(
        url, data=json.dumps(packet).encode(),
        headers={"Content-Type": "application/json", "X-Project": "fish", "Authorization": "Bearer " + key},
    )
    with urllib.request.build_opener(NoRedirect).open(request, timeout=30) as reply:
        if reply.status != 204:
            raise ReportError("Receiver did not acknowledge the report")


def main():
    mode = os.getenv("REPORT_MODE", "dry-run")
    if mode not in ("report", "dry-run") or not os.getenv("METRICA_TOKEN"):
        raise ReportError("Check report mode and Metrica configuration")
    first, last = last_week(dt.datetime.now(MSK))
    packet = None
    for delay in (0, 10, 30):
        if delay:
            time.sleep(delay)
        try:
            if packet is None:
                data = request_json(weekly_url(first, last), headers={"Authorization": "OAuth " + os.environ["METRICA_TOKEN"]})
                packet = payload(first, data)
            if mode == "dry-run":
                print("Closed week validated. No upload.")
                return
            deliver(packet, os.environ["WEEKLY_REPORT_URL"], os.environ["WEEKLY_REPORT_KEY"])
            print("Closed week accepted by receiver.")
            return
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                raise ReportError("Receiver rejected the request") from None
        except (OSError, ReportError):
            pass
    raise ReportError("Weekly report failed after retries")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("Weekly report failed. Check source and receiver configuration.", file=sys.stderr)
        sys.exit(1)
