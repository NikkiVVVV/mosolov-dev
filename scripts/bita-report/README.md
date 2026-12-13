# Weekly analytics for /bita/

The existing GitHub Actions workflow runs on Mondays at 05:35 UTC (08:35 in Moscow). It requests the previous Monday through Sunday in one Metrica query. Scheduled runs can start late. The receiver stores one snapshot per source and week, so retrying the same week replaces its counts.

The entry URL filter is https://mosolov.dev/bita/. Visitor and player counts are unique for the full interval as measured by Metrica. Players are visitors who reached the strike goal. Strikes and opened packs are goal completions. Visits are sessions. The upload contains only those five counts, a source code and a week identifier.

Configure the read-only METRICA_TOKEN and the receiver's WEEKLY_REPORT_URL and WEEKLY_REPORT_KEY as Actions secrets. The workflow does not use a Telegram token or send chat messages. The existing daily_report.py module provides the counter definitions, query builder and validation.

Run the workflow manually on main with dry-run to check the source without uploading, or report to refresh the most recent closed week. The receiver handles the combined delivery separately. No credentials, report bodies or API responses should be printed in public logs.

Run tests with `python3 -m unittest discover -s scripts/bita-report -p 'test_*.py'`.
