import pandas as pd
import re
from collections import defaultdict

log_pattern = r'(.*?)(?: - -)? \[(.*?)\] "(.*?)" (\d+) (\d+|-)'
# Groups: IP/hostname, timestamp, request (method URL protocol), status code, bytes (allowing '-' for no bytes)

data = []

with open('access.log', 'r') as file:
    for line in file:
        match = re.match(log_pattern, line.strip())
        if match:
            ip_hostname, timestamp, request, status, bytes_sent = match.groups()
            inner_match = re.match(r'(\w+) (.+?) (HTTP/\d+\.\d+)', request)
            if inner_match:
                method, url, protocol = inner_match.groups()
                bytes_value = int(bytes_sent) if bytes_sent != '-' else 0
                data.append({
                    'ip_hostname': ip_hostname,
                    'timestamp': timestamp,
                    'method': method,
                    'url': url,
                    'status': int(status),
                    'bytes': bytes_value
                })

# Convert to DataFrame for easier analysis
df = pd.DataFrame(data)

# Save parsed data to a CSV for further use
df.to_csv('newparsed_log.csv', index=False)
print("Log parsing complete. Data saved to 'parsed_log.csv'.")