There's an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json as a single JSON object with exactly these three keys:

- "total_requests": the total number of requests (log lines) in the file, as an integer.
- "unique_ips": the number of distinct client IP addresses that appear, as an integer.
- "top_path": the request path (e.g. "/index.html") that was requested most often, as a string.

Your solution is complete when:

1. /app/report.json exists and contains valid JSON.
2. "total_requests" equals the total number of requests in the log.
3. "unique_ips" equals the number of distinct client IP addresses in the log.
4. "top_path" equals the single most frequently requested path in the log.
