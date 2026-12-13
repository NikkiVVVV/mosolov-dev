import datetime as dt
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit, parse_qs

import weekly_report as report
from daily_report import METRICS, ReportError


class TestWeekly(unittest.TestCase):
    def test_calendar(self):
        monday = dt.datetime.fromisoformat("2026-12-13T21:00:00+00:00")
        self.assertEqual(report.last_week(monday), ("2026-12-07", "2026-12-13"))
        self.assertEqual(report.last_week(monday - dt.timedelta(seconds=1)), ("2026-11-30", "2026-12-06"))
        params = parse_qs(urlsplit(report.weekly_url(*report.last_week(monday))).query)
        self.assertEqual([params["date1"][0], params["date2"][0]], ["2026-12-07", "2026-12-13"])
        self.assertEqual(params["filters"], ["ym:s:startURL=='https://mosolov.dev/bita/'"])

    def test_counts_only(self):
        values = [10, 20, 20, 60] + [40, 10, 5, 3, 2, 16, 24, 1] + [5]
        packet = report.payload("2026-12-07", {"totals": values})
        self.assertEqual(packet["data"]["metrics"], {"Посетителей": 10, "Игроков": 5, "Ударов": 40, "Визитов": 20, "Открыто пачек": 10})
        self.assertEqual(packet["data"]["rows"], [])
        with self.assertRaises(ReportError):
            report.payload("2026-12-07", {"totals": []})

    def test_manual_run_defaults_to_no_delivery(self):
        with patch.dict(report.os.environ, {"METRICA_TOKEN": "test"}, clear=True), patch.object(report, "request_json", return_value={"totals":[0]*len(METRICS)}), patch.object(report, "deliver") as send:
            report.main()
            send.assert_not_called()

    def test_retry_reuses_one_snapshot(self):
        config = {"METRICA_TOKEN":"test", "WEEKLY_REPORT_URL":"https://example.invalid", "WEEKLY_REPORT_KEY":"test", "REPORT_MODE":"report"}
        with patch.dict(report.os.environ, config), patch.object(report, "request_json", return_value={"totals":[0]*len(METRICS)}) as fetch, patch.object(report.time, "sleep"), patch.object(report, "deliver", side_effect=[TimeoutError(),None]) as send:
            report.main()
            self.assertEqual(send.call_count, 2)
            fetch.assert_called_once()
