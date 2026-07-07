There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` — integer, total number of log lines (excluding blank lines)
- `unique_ips` — integer, number of distinct client IP addresses
- `top_path` — string, the URL path with the most requests

Success criteria:

1. `/app/report.json` exists and contains valid JSON with the key `total_requests` set to the correct count of log entries.
2. `/app/report.json` contains the key `unique_ips` set to the correct number of distinct client IP addresses seen in the log.
3. `/app/report.json` contains the key `top_path` set to the URL path string that appears most frequently across all log entries.
