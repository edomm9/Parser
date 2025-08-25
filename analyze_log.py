import pandas as pd
df = pd.read_csv('newparsed_log.csv')

# Task 1: Which IP addresses are making the most requests?
print("Task 1: Top IP/Hostnames by Request Count")
top_ips = df['ip_hostname'].value_counts().head(10)
print(top_ips)

# Task 2: What are the most requested URLs?
print("\nTask 2: Most Frequently Accessed URLs")
top_urls = df['url'].value_counts().head(10)
print(top_urls)

# Task 3: Which HTTP methods (GET, POST, etc.) are being used?
print("\nTask 3: HTTP Method Usage Frequency")
method_usage = df['method'].value_counts()
print(method_usage)

# Task 4: What are the most common HTTP status codes?
print("\nTask 4: HTTP Status Code Occurrences")
status_counts = df['status'].value_counts()
print(status_counts)

# Task 5: What is the distribution of request times?
print("Task 5: Peak Traffic Periods (Requests per Hour)")
df['timestamp'] = pd.to_datetime(df['timestamp'], format='%d/%b/%Y:%H:%M:%S %z')
traffic_by_hour = df.groupby(df['timestamp'].dt.hour).size().sort_index()
print("Hour | Requests | Percentage of Total")
print("-" * 40)
total_requests = traffic_by_hour.sum()
for hour, count in traffic_by_hour.items():
    percentage = (count / total_requests * 100).round(2)
    am_pm = "AM" if hour < 12 else "PM"
    display_hour = hour % 12 if hour % 12 != 0 else 12
    print(f"{display_hour:2} {am_pm} | {count:8} | {percentage:6.2f}%")
print()


# Task 6: List 10 Hostnames/Domains Resolve to IP?
print("\nTask 6: Top 10 Hostnames/Domains")
# Note: This assumes ip_hostname contains hostnames; no DNS lookup is performed here
unique_hostnames = df['ip_hostname'].value_counts().head(10)
print(unique_hostnames)

# Task 7: Are there any 404 errors, and which URLs are causing them?
print("\nTask 7: 404 Errors and Triggering URLs")
errors_404 = df[df['status'] == 404]
if not errors_404.empty:
    print(f"Total 404 errors: {len(errors_404)}")
    print("URLs causing 404 errors:")
    print(errors_404['url'].value_counts())
else:
    print("No 404 errors found.")

# Task 8: Which IP addresses generate the most 404 errors?
print("\nTask 8: IP/Hostnames with Most 404 Errors")
if not errors_404.empty:
    top_404_ips = errors_404['ip_hostname'].value_counts().head(10)
    print(top_404_ips)
else:
    print("No 404 errors to analyze.")