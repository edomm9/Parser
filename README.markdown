# Web Server Log Analyzer

This project provides Python scripts to parse and analyze web server access logs.

## Overview
- **parse_log.py**: Parses access logs using regex to extract IP/hostname, timestamp, method, URL, status, and bytes, saving results to `parsed_log.csv`.
- **analyze_log.py**: Analyzes the parsed data to report:
  - Top IP addresses and URLs
  - HTTP method and status code frequencies
  - Peak traffic hours (in a readable 12-hour format with percentages)
  - 404 errors and their sources

## Usage
1. Place your `access.log` file in the project directory.
2. Run `python parse_log.py` to generate `parsed_log.csv`.
3. Run `python analyze_log.py` to view the analysis.

## Requirements
- Python 3.x
- Pandas (`pip install pandas`)

## Notes
- Optimized for large log files (~45,000 lines).
- Handles 404 errors with missing bytes (`-`).
- Outputs clear, formatted results for easy interpretation.