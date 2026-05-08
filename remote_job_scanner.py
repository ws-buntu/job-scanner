#!/usr/bin/env python3
"""
Remote Python/Linux Job Scanner
================================

Scans multiple popular job platforms for:
- Remote Python jobs
- Remote Linux jobs
- DevOps / Cloud / Security jobs
- Backend engineering jobs

Supported platforms:
- RemoteOK
- Remotive
- We Work Remotely
- Arbeitnow

Features:
- Multi-site aggregation
- Keyword filtering
- Duplicate removal
- CSV export
- JSON export
- Colorized terminal output
- Easy extension

Author: CHARLES-WESLEY ADJEI
"""

import requests
import csv
import json
import time
from datetime import datetime
from urllib.parse import quote
from bs4 import BeautifulSoup

# =========================
# CONFIGURATION
# =========================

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

OUTPUT_CSV = "remote_jobs.csv"
OUTPUT_JSON = "remote_jobs.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

# =========================
# UTILITIES
# =========================

def contains_keyword(text):
    text = text.lower()
    return any(keyword.lower() in text for keyword in KEYWORDS)


def save_to_csv(jobs):
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "source",
                "title",
                "company",
                "location",
                "url",
                "date"
            ]
        )
        writer.writeheader()
        writer.writerows(jobs)


def save_to_json(jobs):
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=4)


def print_job(job):
    print("=" * 80)
    print(f"[{job['source']}]")
    print(f"Title    : {job['title']}")
    print(f"Company  : {job['company']}")
    print(f"Location : {job['location']}")
    print(f"Date     : {job['date']}")
    print(f"URL      : {job['url']}")
    print("=" * 80)
    print()


# =========================
# REMOTEOK
# =========================

def fetch_remoteok():
    jobs = []

    try:
        url = "https://remoteok.com/api"

        response = requests.get(url, headers=HEADERS, timeout=20)
        data = response.json()

        for item in data[1:]:

            title = item.get("position", "")
            company = item.get("company", "")
            location = item.get("location", "Remote")
            job_url = (
                f"https://remoteok.com/remote-jobs/"
                f"{item.get('slug', '')}"
            )

            combined = f"{title} {company}"

            if contains_keyword(combined):

                jobs.append({
                    "source": "RemoteOK",
                    "title": title,
                    "company": company,
                    "location": location,
                    "url": job_url,
                    "date": str(item.get("date", ""))
                })

    except Exception as e:
        print(f"[RemoteOK ERROR] {e}")

    return jobs


# =========================
# REMOTIVE
# =========================

def fetch_remotive():
    jobs = []

    try:
        url = "https://remotive.com/api/remote-jobs"

        response = requests.get(url, headers=HEADERS, timeout=20)
        data = response.json()

        for item in data.get("jobs", []):

            title = item.get("title", "")
            company = item.get("company_name", "")
            location = item.get("candidate_required_location", "Remote")
            job_url = item.get("url", "")

            combined = f"{title} {company}"

            if contains_keyword(combined):

                jobs.append({
                    "source": "Remotive",
                    "title": title,
                    "company": company,
                    "location": location,
                    "url": job_url,
                    "date": item.get("publication_date", "")
                })

    except Exception as e:
        print(f"[Remotive ERROR] {e}")

    return jobs


# =========================
# WE WORK REMOTELY
# =========================

def fetch_weworkremotely():
    jobs = []

    try:
        search_query = quote("python linux")

        url = (
            f"https://weworkremotely.com/remote-jobs/search"
            f"?term={search_query}"
        )

        response = requests.get(url, headers=HEADERS, timeout=20)

        soup = BeautifulSoup(response.text, "html.parser")

        listings = soup.find_all("li", class_="feature")

        for item in listings:

            try:
                title = item.find("span", class_="title").text.strip()
                company = item.find("span", class_="company").text.strip()

                link = item.find("a")["href"]

                if not link.startswith("http"):
                    link = f"https://weworkremotely.com{link}"

                if contains_keyword(title):

                    jobs.append({
                        "source": "WeWorkRemotely",
                        "title": title,
                        "company": company,
                        "location": "Remote",
                        "url": link,
                        "date": datetime.now().strftime("%Y-%m-%d")
                    })

            except Exception:
                continue

    except Exception as e:
        print(f"[WWR ERROR] {e}")

    return jobs


# =========================
# ARBEITNOW
# =========================

def fetch_arbeitnow():
    jobs = []

    try:
        url = "https://www.arbeitnow.com/api/job-board-api"

        response = requests.get(url, headers=HEADERS, timeout=20)
        data = response.json()

        for item in data.get("data", []):

            title = item.get("title", "")
            company = item.get("company_name", "")
            location = item.get("location", "Remote")
            job_url = item.get("url", "")

            combined = f"{title} {company}"

            if contains_keyword(combined):

                jobs.append({
                    "source": "Arbeitnow",
                    "title": title,
                    "company": company,
                    "location": location,
                    "url": job_url,
                    "date": item.get("created_at", "")
                })

    except Exception as e:
        print(f"[Arbeitnow ERROR] {e}")

    return jobs


# =========================
# DEDUPLICATION
# =========================

def deduplicate_jobs(jobs):

    seen = set()
    unique_jobs = []

    for job in jobs:

        identifier = (
            job["title"].lower(),
            job["company"].lower()
        )

        if identifier not in seen:
            seen.add(identifier)
            unique_jobs.append(job)

    return unique_jobs


# =========================
# MAIN
# =========================

def main():

    print("\n[+] Scanning Remote Job Platforms...\n")

    all_jobs = []

    all_jobs.extend(fetch_remoteok())
    time.sleep(1)

    all_jobs.extend(fetch_remotive())
    time.sleep(1)

    all_jobs.extend(fetch_weworkremotely())
    time.sleep(1)

    all_jobs.extend(fetch_arbeitnow())

    unique_jobs = deduplicate_jobs(all_jobs)

    print(f"\n[+] Total Jobs Found: {len(unique_jobs)}\n")

    for job in unique_jobs:
        print_job(job)

    save_to_csv(unique_jobs)
    save_to_json(unique_jobs)

    print(f"[+] CSV saved as: {OUTPUT_CSV}")
    print(f"[+] JSON saved as: {OUTPUT_JSON}")


if __name__ == "__main__":
    main()