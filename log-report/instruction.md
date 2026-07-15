Parse the access log located at /app/access.log and generate a JSON report.



Save the report to /app/report.json.



Success criteria:

1\. Create a valid JSON object at /app/report.json.

2\. Include a field named "total\_requests" containing the total number of requests in the log.

3\. Include a field named "unique\_ips" containing the number of unique client IP addresses.

4\. Include a field named "top\_path" containing the most frequently requested path.

