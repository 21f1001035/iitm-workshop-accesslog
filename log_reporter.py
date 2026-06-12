#!/usr/bin/env python3
"""
Web Server Access Log Reporter

This module parses web server access logs and generates structured CSV output
along with statistical analysis and error reporting.

Features:
    - Parse 500+ line access logs into normalized CSV
    - Generate endpoint usage statistics
    - Count and categorize HTTP errors (4xx/5xx)
    - Create professional markdown reports
    - Zero external dependencies (Python stdlib only)

Usage:
    python3 log_reporter.py
    
    Expects:
    - Input: access.log (in current directory)
    
    Generates:
    - clean_requests.csv: Normalized request data
    - log_report.md: Statistical analysis and report

Author: Copilot
License: MIT
"""

import csv
import re
from collections import defaultdict


# ============================================================================
# PARSING FUNCTIONS
# ============================================================================

def parse_log_line(line):
    """
    Parse a single web server access log line.
    
    Expected Format:
        IP [ISO-timestamp] "HTTP_METHOD endpoint HTTP_VERSION" status response_ms
        
    Example:
        10.0.6.128 [2026-06-08T00:04:12Z] "POST /api/export HTTP/1.1" 201 1489ms
    
    Args:
        line (str): Single line from access log file
        
    Returns:
        dict: Parsed fields {timestamp, method, endpoint, status, response_ms}
        None: If line format is invalid or cannot be parsed
        
    Note:
        The regex pattern is strict to catch malformed entries. Invalid lines
        are logged as warnings but do not halt processing.
    """
    # Regex pattern to match Apache/Nginx combined log format variant
    # Groups: (1) IP address, (2) ISO timestamp, (3) HTTP method, (4) endpoint,
    #         (5) HTTP status code, (6) response time in ms
    pattern = r'(\S+)\s+\[(\S+)\]\s+"(\w+)\s+(\S+)\s+\S+"\s+(\d+)\s+(\d+)ms'
    
    match = re.match(pattern, line)
    
    if not match:
        return None
    
    # Extract and convert matched groups
    ip, timestamp, method, endpoint, status, response_ms = match.groups()
    
    # Return structured dictionary with proper type conversions
    return {
        'timestamp': timestamp,      # ISO 8601 format (2026-06-08T00:04:12Z)
        'method': method,            # HTTP method (GET, POST, PUT, DELETE, etc)
        'endpoint': endpoint,        # API endpoint (/api/users, /login, etc)
        'status': int(status),       # HTTP status code (200, 404, 500, etc)
        'response_ms': int(response_ms)  # Response time in milliseconds
    }


def parse_access_log(filename):
    """
    Read and parse all requests from an access log file.
    
    This function processes each line in the access.log file and extracts
    structured request information. It handles missing files gracefully and
    logs warnings for unparseable lines without stopping processing.
    
    Args:
        filename (str): Path to access log file (default: 'access.log')
        
    Returns:
        list: Parsed requests as dictionaries, or empty list if file not found
        
    Side Effects:
        - Prints warnings for unparseable lines
        - Prints error message if file not found
        
    Example:
        requests = parse_access_log('access.log')
        print(f"Parsed {len(requests)} requests")
    """
    requests = []
    
    try:
        # Open file in read mode with explicit encoding
        with open(filename, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                # Strip leading/trailing whitespace
                line = line.strip()
                
                # Skip empty lines
                if not line:
                    continue
                
                # Parse line and append if successful
                parsed = parse_log_line(line)
                if parsed:
                    requests.append(parsed)
                else:
                    # Log warning but continue processing
                    print(f"Warning: Could not parse line {line_num}: {line[:50]}...")
        
        return requests
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        print("Please ensure access.log exists in the current directory")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []


# ============================================================================
# OUTPUT FUNCTIONS
# ============================================================================

def write_clean_csv(requests, output_filename):
    """
    Write parsed and normalized request data to CSV file.
    
    The CSV output is suitable for import into spreadsheet applications or
    data analysis tools. It contains one request per row with columns for
    timestamp, HTTP method, endpoint, status code, and response time.
    
    Args:
        requests (list): List of parsed request dictionaries
        output_filename (str): Output CSV file name
        
    Returns:
        bool: True if successful, False otherwise
        
    Side Effects:
        - Creates/overwrites output file
        - Prints status message
        
    CSV Format:
        timestamp,method,endpoint,status,response_ms
        2026-06-08T00:04:12Z,POST,/api/export,201,1489
        ...
    """
    if not requests:
        print("No requests to write")
        return False
    
    try:
        # Define CSV column order
        fieldnames = ['timestamp', 'method', 'endpoint', 'status', 'response_ms']
        
        # Write CSV with header row
        with open(output_filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(requests)
        
        print(f"✓ Wrote {len(requests)} requests to {output_filename}")
        return True
    
    except Exception as e:
        print(f"Error writing CSV: {e}")
        return False


def count_requests_per_endpoint(requests):
    """
    Aggregate request counts grouped by endpoint.
    
    This function is useful for identifying which API endpoints or routes
    receive the most traffic. Results are sorted by count in descending order
    (highest traffic first).
    
    Args:
        requests (list): Parsed request dictionaries
        
    Returns:
        dict: {endpoint: request_count} sorted by count descending
        
    Example:
        endpoints = count_requests_per_endpoint(requests)
        # Returns: {'/api/orders': 117, '/api/users': 83, ...}
    """
    # Use defaultdict to safely increment counts
    counts = defaultdict(int)
    
    for req in requests:
        counts[req['endpoint']] += 1
    
    # Sort by count (descending) then by endpoint name (alphabetically)
    return dict(sorted(counts.items(), key=lambda x: (-x[1], x[0])))


def count_errors(requests):
    """
    Analyze HTTP errors and categorize them by status code.
    
    HTTP errors are grouped into two categories:
    - 4xx: Client errors (e.g., 400 Bad Request, 404 Not Found, 403 Forbidden)
    - 5xx: Server errors (e.g., 500 Internal Server Error, 503 Service Unavailable)
    
    Args:
        requests (list): Parsed request dictionaries
        
    Returns:
        dict: Error statistics
        {
            '4xx': {404: 8, 400: 2, ...},      # 4xx errors by status code
            '5xx': {500: 12, 503: 8, ...},    # 5xx errors by status code
            'total_4xx': 10,                   # Total 4xx count
            'total_5xx': 20                    # Total 5xx count
        }
        
    Example:
        errors = count_errors(requests)
        print(f"404 Not Found: {errors['4xx'].get(404, 0)}")
        print(f"Total Server Errors: {errors['total_5xx']}")
    """
    # Use defaultdicts to safely build error counts by status code
    errors_4xx = defaultdict(int)
    errors_5xx = defaultdict(int)
    
    # Categorize each error response by status code range
    for req in requests:
        status = req['status']
        
        if 400 <= status < 500:
            # Client error: 4xx status code
            errors_4xx[status] += 1
        elif 500 <= status < 600:
            # Server error: 5xx status code
            errors_5xx[status] += 1
    
    # Return structured error statistics
    return {
        '4xx': dict(sorted(errors_4xx.items())),  # Sort by status code
        '5xx': dict(sorted(errors_5xx.items())),  # Sort by status code
        'total_4xx': sum(errors_4xx.values()),
        'total_5xx': sum(errors_5xx.values())
    }


def generate_report(requests, output_filename):
    """
    Generate comprehensive markdown report with statistics and analysis.
    
    The report includes:
    - Summary statistics (total requests, errors, average response time)
    - Requests per endpoint table
    - Error breakdown by status code
    - Top 5 endpoints by traffic
    
    This is useful for presentations, documentation, and operational reviews.
    
    Args:
        requests (list): Parsed request dictionaries
        output_filename (str): Output markdown file name
        
    Returns:
        bool: True if successful, False otherwise
        
    Side Effects:
        - Creates/overwrites output markdown file
        - Prints status message
    """
    # Calculate statistics
    endpoint_counts = count_requests_per_endpoint(requests)
    errors = count_errors(requests)
    
    # Compute metrics
    total_requests = len(requests)
    total_errors = errors['total_4xx'] + errors['total_5xx']
    error_rate = (total_errors / total_requests * 100) if total_requests > 0 else 0
    
    # Calculate average response time (in milliseconds)
    avg_response_ms = (sum(r['response_ms'] for r in requests) / total_requests 
                       if requests else 0)
    
    # Build markdown report string
    report = f"""# Web Server Access Log Report

## Summary Statistics

- **Total Requests**: {total_requests}
- **Total Errors (4xx + 5xx)**: {total_errors} ({error_rate:.1f}%)
- **Average Response Time**: {avg_response_ms:.0f}ms
- **4xx Errors (Client)**: {errors['total_4xx']}
- **5xx Errors (Server)**: {errors['total_5xx']}

## Requests Per Endpoint

| Endpoint | Request Count |
|----------|---------------|
"""
    
    # Add endpoint statistics table
    for endpoint, count in endpoint_counts.items():
        report += f"| {endpoint} | {count} |\n"
    
    # Add error details section
    report += f"""
## Error Analysis

### 4xx Errors (Client Errors)

Client errors typically indicate issues with the request itself (bad parameters,
missing authentication, resource not found, etc).

"""
    
    if errors['4xx']:
        for status, count in errors['4xx'].items():
            report += f"- HTTP {status}: {count} errors\n"
    else:
        report += "- None\n"
    
    report += f"""
### 5xx Errors (Server Errors)

Server errors indicate issues on the backend (application crashes, database
failures, service overload, etc). These should be investigated and addressed.

"""
    
    if errors['5xx']:
        for status, count in errors['5xx'].items():
            report += f"- HTTP {status}: {count} errors\n"
    else:
        report += "- None\n"
    
    # Add top endpoints section
    report += f"""
## Top 5 Endpoints by Request Volume

These endpoints handle the most traffic and should be prioritized for
performance optimization and monitoring.

"""
    
    for i, (endpoint, count) in enumerate(list(endpoint_counts.items())[:5], 1):
        report += f"{i}. **{endpoint}**: {count} requests\n"
    
    # Write report to file
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"✓ Generated report: {output_filename}")
        return True
    except Exception as e:
        print(f"Error writing report: {e}")
        return False


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """
    Main entry point for the log reporter.
    
    Orchestrates the complete workflow:
    1. Parse access.log file
    2. Write cleaned data to clean_requests.csv
    3. Generate statistical report as log_report.md
    4. Display quick summary statistics
    
    This function is called when the script is executed directly.
    """
    print("=" * 60)
    print("Web Server Access Log Reporter")
    print("=" * 60)
    print()
    
    # Step 1: Parse the access log
    print("📖 Parsing access.log...")
    requests = parse_access_log('access.log')
    
    if not requests:
        print("❌ No requests parsed. Exiting.")
        return False
    
    print(f"✓ Parsed {len(requests)} requests successfully\n")
    
    # Step 2: Write cleaned CSV output
    print("📊 Creating clean_requests.csv...")
    if not write_clean_csv(requests, 'clean_requests.csv'):
        return False
    print()
    
    # Step 3: Generate detailed report
    print("📝 Generating log_report.md...")
    if not generate_report(requests, 'log_report.md'):
        return False
    print()
    
    # Step 4: Display summary statistics
    print("=" * 60)
    print("Summary Statistics")
    print("=" * 60)
    
    endpoint_counts = count_requests_per_endpoint(requests)
    errors = count_errors(requests)
    
    print(f"Total Requests:    {len(requests)}")
    print(f"Unique Endpoints:  {len(endpoint_counts)}")
    print(f"4xx Client Errors: {errors['total_4xx']}")
    print(f"5xx Server Errors: {errors['total_5xx']}")
    print("=" * 60)
    print()
    print("✓ Log analysis complete! Check log_report.md for details.")
    
    return True


# Script entry point
if __name__ == '__main__':
    main()
