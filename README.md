# Remote Python/Linux Job Scanner

A powerful Python-based remote job aggregation tool that scans multiple popular job platforms for:

- Python Jobs
- Linux Jobs
- DevOps Roles
- Cloud Engineering Jobs
- Cybersecurity Roles
- Backend Engineering Positions
- AWS/Django/Flask Opportunities

The scanner aggregates jobs from multiple sources, removes duplicates, and exports results into CSV and JSON formats.

---

## Features

## Multi-Platform Scanning

Currently supports:

- RemoteOK
- Remotive
- We Work Remotely
- Arbeitnow

---

## Smart Keyword Filtering

Automatically filters jobs using configurable keywords:

```python
KEYWORDS = [
    "python",
    "linux",
    "devops",
    "backend",
    "cloud",
    "security",
    "django",
    "flask",
    "aws",
    "cybersecurity",
]
```

---

## Export Capabilities

Exports results into:

- CSV
- JSON

---

## Duplicate Removal

Removes duplicate job listings automatically.

---

## Modular Architecture

Easy to extend with:

- Additional job sites
- AI filtering
- Telegram alerts
- Email notifications
- Databases
- Dashboards

---

## Project Structure

```text
remote-job-scanner/
│
├── remote_jobs_scanner.py
├── remote_jobs.csv
├── remote_jobs.json
├── requirements.txt
└── README.md
```

---

## Installation

## Clone Repository

```bash
git clone https://github.com/ws-buntu/remote-job-scanner.git

cd remote-job-scanner
```

---

## Create Virtual Environment

### Linux/macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install requests beautifulsoup4
```

---

## Usage

Run the scanner:

```bash
python3 remote_jobs_scanner.py
```

---

## Output

After execution:

```text
remote_jobs.csv
remote_jobs.json
```

will be generated automatically.

---

## Example Output

```text
================================================================================
[RemoteOK]
Title    : Senior Python Engineer
Company  : Example Corp
Location : Worldwide
Date     : 2026-05-08
URL      : https://remoteok.com/remote-jobs/12345
================================================================================
```

---

## Supported Platforms

| Platform | Method |
| RemoteOK | API |
| Remotive | API |
| We Work Remotely | Web Scraping |
| Arbeitnow | API |

---

## Future Improvements

## Planned Enhancements

- Async scanning with aiohttp
- PostgreSQL integration
- AI-powered job ranking
- Resume matching engine
- Telegram notifications
- Email alerts
- Streamlit dashboard
- FastAPI backend
- Docker deployment
- Kubernetes support
- CI/CD pipelines
- Auto-apply workflows

---

## Production Upgrade Architecture

```text
Scrapers/APIs
      ↓
Queue System
      ↓
Normalization Engine
      ↓
AI Ranking Engine
      ↓
PostgreSQL Database
      ↓
FastAPI Backend
      ↓
React Dashboard
      ↓
Notification System
```

---

## Requirements

- Python 3.9+
- requests
- beautifulsoup4

---

## Create requirements.txt

```text
requests
beautifulsoup4
```

---

## Security Notes

- Respect robots.txt policies
- Avoid aggressive scraping
- Use API endpoints whenever available
- Consider rotating proxies for large-scale deployments

---

## License

MIT License

---

## Author

CHARLES-WESLEY ADJEI (SCHWAK)

BSc Computer Science | Linux Enthusiast | Cybersecurity Enthusiast | Python Developer
