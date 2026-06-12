# Web Server Access Log Reporter

Parse and analyze web server access logs with ease. This tool normalizes messy log files into clean CSV data and generates professional statistical reports.

## 📋 Overview

**What it does:**
- Parses 500+ line web server access logs into structured format
- Generates clean CSV file suitable for analysis and import into spreadsheets
- Creates detailed markdown report with statistics
- Identifies and categorizes HTTP errors (4xx client errors, 5xx server errors)
- Provides endpoint usage rankings and performance metrics

**Why use it:**
- Zero external dependencies (Python standard library only)
- Cross-platform compatible (Windows, macOS, Linux)
- Fast processing of large log files
- Professional output suitable for presentations and reports
- Easy integration with data analysis workflows

## 🚀 Quick Start

### 1. Download the Repository

```bash
git clone https://github.com/21f1001035/iitm-workshop-accesslog.git
cd iitm-workshop-accesslog
```

### 2. Prepare Your Access Log

Place your `access.log` file in the project directory.

**Expected format:**
```
10.0.6.128 [2026-06-08T00:04:12Z] "POST /api/export HTTP/1.1" 201 1489ms
10.0.0.79 [2026-06-08T00:15:02Z] "GET /api/orders HTTP/1.1" 200 66ms
```

### 3. Run the Reporter

```bash
python3 log_reporter.py
```

### 4. View Results

- **clean_requests.csv** - Normalized request data
- **log_report.md** - Statistical analysis and report

## 📦 Installation

### Windows 10/11

1. **Install Python 3.6+**
   - Download from https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Click "Install Now"

2. **Clone Repository**
   ```bash
   git clone https://github.com/21f1001035/iitm-workshop-accesslog.git
   cd iitm-workshop-accesslog
   ```

3. **Place Your Log File**
   - Save your `access.log` in the project directory

4. **Run the Tool**
   ```bash
   python log_reporter.py
   ```

### macOS

1. **Install Python 3.6+** (if not already installed)
   ```bash
   # Using Homebrew (recommended)
   brew install python3
   
   # Or download from https://www.python.org/downloads/
   ```

2. **Clone Repository**
   ```bash
   git clone https://github.com/21f1001035/iitm-workshop-accesslog.git
   cd iitm-workshop-accesslog
   ```

3. **Place Your Log File**
   ```bash
   cp your-access.log accesslog/access.log
   ```

4. **Run the Tool**
   ```bash
   python3 log_reporter.py
   ```

### Linux (Ubuntu/Debian)

1. **Install Python 3.6+**
   ```bash
   sudo apt-get update
   sudo apt-get install python3 python3-pip git
   ```

2. **Clone Repository**
   ```bash
   git clone https://github.com/21f1001035/iitm-workshop-accesslog.git
   cd iitm-workshop-accesslog
   ```

3. **Place Your Log File**
   ```bash
   cp your-access.log ./access.log
   ```

4. **Run the Tool**
   ```bash
   python3 log_reporter.py
   ```

### Linux (CentOS/RHEL)

1. **Install Python 3.6+**
   ```bash
   sudo yum install python3 python3-pip git
   ```

2. **Clone Repository**
   ```bash
   git clone https://github.com/21f1001035/iitm-workshop-accesslog.git
   cd iitm-workshop-accesslog
   ```

3. **Place Your Log File**
   ```bash
   cp your-access.log ./access.log
   ```

4. **Run the Tool**
   ```bash
   python3 log_reporter.py
   ```

## 📊 Input Format

The tool expects access logs in the following format:

```
IP [ISO-TIMESTAMP] "HTTP_METHOD ENDPOINT HTTP_VERSION" STATUS_CODE RESPONSE_TIMEms
```

**Example:**
```
10.0.6.128 [2026-06-08T00:04:12Z] "POST /api/export HTTP/1.1" 201 1489ms
10.0.0.79 [2026-06-08T00:15:02Z] "GET /api/orders HTTP/1.1" 200 66ms
10.0.2.192 [2026-06-08T00:15:12Z] "GET /api/users HTTP/1.1" 200 79ms
```

**Field Descriptions:**
- **IP**: Client IP address (e.g., 10.0.6.128)
- **ISO-TIMESTAMP**: Request timestamp in ISO 8601 format (e.g., 2026-06-08T00:04:12Z)
- **HTTP_METHOD**: HTTP verb (GET, POST, PUT, DELETE, PATCH, etc.)
- **ENDPOINT**: API endpoint or route (e.g., /api/export, /login)
- **HTTP_VERSION**: HTTP protocol version (HTTP/1.1, HTTP/2, etc.)
- **STATUS_CODE**: HTTP response status (200, 404, 500, etc.)
- **RESPONSE_TIME**: Response time in milliseconds followed by "ms" (e.g., 1489ms)

## 📤 Output Files

### clean_requests.csv

Normalized CSV file with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| timestamp | Request time (ISO 8601) | 2026-06-08T00:04:12Z |
| method | HTTP method | POST |
| endpoint | API endpoint | /api/export |
| status | HTTP status code | 201 |
| response_ms | Response time in milliseconds | 1489 |

**Example:**
```csv
timestamp,method,endpoint,status,response_ms
2026-06-08T00:04:12Z,POST,/api/export,201,1489
2026-06-08T00:15:02Z,GET,/api/orders,200,66
2026-06-08T00:15:12Z,GET,/api/users,200,79
```

### log_report.md

Markdown report containing:

1. **Summary Statistics**
   - Total requests processed
   - Error count and rate
   - Average response time
   - 4xx and 5xx error breakdown

2. **Requests Per Endpoint**
   - Table showing all endpoints and their request counts
   - Sorted by traffic volume (highest first)

3. **Error Analysis**
   - Client errors (4xx) by status code
   - Server errors (5xx) by status code
   - Detailed breakdown of each error type

4. **Top 5 Endpoints**
   - Ranked list of endpoints with highest traffic
   - Useful for capacity planning and optimization

**Example Report Section:**
```markdown
## Summary Statistics

- **Total Requests**: 500
- **Total Errors (4xx + 5xx)**: 28 (5.6%)
- **Average Response Time**: 396ms
- **4xx Errors (Client)**: 8
- **5xx Errors (Server)**: 20

## Top 5 Endpoints by Request Volume

1. **/api/orders**: 117 requests
2. **/api/users**: 83 requests
3. **/api/export**: 69 requests
4. **/login**: 66 requests
5. **/api/search**: 64 requests
```

## 🔍 Features

### Robust Parsing
- Handles various timestamp formats
- Skips empty lines gracefully
- Logs warnings for unparseable lines
- Continues processing even if some lines fail

### Comprehensive Analysis
- Aggregates statistics by endpoint
- Categorizes errors by HTTP status code
- Calculates average response times
- Identifies top-performing and problem endpoints

### Professional Output
- Clean CSV format for data analysis tools
- Formatted markdown report for documentation
- Clear visual hierarchy and organization
- Ready for presentations and stakeholder reviews

### Zero Dependencies
- Uses only Python standard library
- No pip packages required
- Works offline after cloning
- Minimal file footprint

## 🛠️ Usage Examples

### Basic Usage

```bash
python3 log_reporter.py
```

Output:
```
============================================================
Web Server Access Log Reporter
============================================================

📖 Parsing access.log...
✓ Parsed 500 requests successfully

📊 Creating clean_requests.csv...
✓ Wrote 500 requests to clean_requests.csv

📝 Generating log_report.md...
✓ Generated report: log_report.md

============================================================
Summary Statistics
============================================================
Total Requests:    500
Unique Endpoints:  7
4xx Client Errors: 8
5xx Server Errors: 20
============================================================

✓ Log analysis complete! Check log_report.md for details.
```

### Analyzing Multiple Log Files

```bash
# Process first log file
mv access.log access_day1.log
cp day1-access.log access.log
python3 log_reporter.py

# Move outputs with descriptive names
mv clean_requests.csv clean_requests_day1.csv
mv log_report.md log_report_day1.md

# Process second log file
cp day2-access.log access.log
python3 log_reporter.py
mv clean_requests.csv clean_requests_day2.csv
mv log_report.md log_report_day2.md

# Compare reports
diff log_report_day1.md log_report_day2.md
```

### Filtering Results

```bash
# View only 5xx errors from CSV
grep "^[0-9]*,5" clean_requests.csv

# View only GET requests
grep ",GET," clean_requests.csv

# View only specific endpoint
grep "/api/users" clean_requests.csv
```

## ❓ Troubleshooting

### Problem: "File 'access.log' not found"

**Solution:**
- Ensure `access.log` is in the current directory
- Check file name spelling and capitalization
- Use full path if file is elsewhere:

```bash
python3 log_reporter.py
# Edit log_reporter.py line 137: parse_access_log('path/to/access.log')
```

### Problem: "Could not parse line X"

**Solution:**
- This is a warning; the script continues processing
- Check if log format matches expected pattern
- Ensure timestamps are ISO 8601 format: YYYY-MM-DDTHH:MM:SSZ
- Verify response time includes "ms" suffix (e.g., 123ms not 123)

### Problem: Empty or no output files

**Solution:**
- Check that access.log contains valid lines
- Verify format matches examples in Input Format section
- Run with verbose output to debug:

```bash
python3 log_reporter.py 2>&1 | tee debug.log
```

### Problem: Permission denied (Linux/macOS)

**Solution:**
```bash
# Make script executable
chmod +x log_reporter.py

# Run with python3
python3 log_reporter.py
```

### Problem: Python command not found (Windows)

**Solution:**
- Add Python to PATH during installation or:

```bash
# Use full path
C:\Python39\python.exe log_reporter.py

# Or add to PATH manually in System Environment Variables
```

## 📝 Data Transformation Examples

### Original vs. Cleaned Data

**Original (messy):**
```
10.0.6.128 [2026-06-08T00:04:12Z] "POST /api/export HTTP/1.1" 201 1489ms
```

**Cleaned (CSV):**
```csv
timestamp,method,endpoint,status,response_ms
2026-06-08T00:04:12Z,POST,/api/export,201,1489
```

**Benefits:**
- Timestamp is standard ISO format
- Method extracted separately (easy to filter)
- Endpoint isolated (enables grouping analysis)
- Status and response time are numeric (enables calculations)
- Ready for spreadsheet or database import

## 🎓 Learning Resources

### Understanding HTTP Status Codes

**2xx - Success**
- 200 OK: Request succeeded
- 201 Created: Resource created successfully

**3xx - Redirection**
- 301 Moved Permanently: Resource moved
- 304 Not Modified: Cached version is valid

**4xx - Client Error**
- 400 Bad Request: Invalid request parameters
- 401 Unauthorized: Authentication required
- 403 Forbidden: Access denied
- 404 Not Found: Resource does not exist

**5xx - Server Error**
- 500 Internal Server Error: Application error
- 503 Service Unavailable: Server overloaded or down

### Understanding Response Times

- **< 100ms**: Excellent (fast response)
- **100-300ms**: Good (acceptable response)
- **300-1000ms**: Fair (noticeable delay)
- **> 1000ms**: Slow (needs optimization)

## 🤝 Contributing

Found an issue? Have an improvement? 

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit with descriptive message
5. Push to branch
6. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

Created for IITM Workshop on Data Processing and Analysis.

## 🔗 Links

- **Repository**: https://github.com/21f1001035/iitm-workshop-accesslog
- **Related Project**: https://github.com/21f1001035/iitm-workshop-12jun2026 (Orders Data Cleaner)

## 📞 Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section above
2. Review the FAQ section below
3. Open an issue on GitHub

## ❓ FAQ

**Q: Can I use this tool on large log files (1GB+)?**
A: Yes, the tool processes logs line-by-line, so memory usage stays low. Processing speed depends on disk I/O and CPU.

**Q: What Python versions are supported?**
A: Python 3.6 and above (no Python 2 support).

**Q: Can I modify the tool for my log format?**
A: Yes! The `parse_log_line()` function uses a regex pattern. Modify the pattern to match your format.

**Q: Is the CSV output suitable for Excel/Google Sheets?**
A: Yes, the CSV is fully compatible. Open clean_requests.csv directly in Excel or import into Google Sheets.

**Q: Can I run this on a web server?**
A: Yes, you can integrate it into automated log analysis pipelines. Set up a cron job or task scheduler.

**Q: How do I compare multiple log files?**
A: Generate reports for each file, then compare the markdown reports or import CSVs into a spreadsheet.

---

**Ready to analyze your logs?** Start with `python3 log_reporter.py`! 🚀
