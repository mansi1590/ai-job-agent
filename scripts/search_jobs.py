import csv
import requests
from bs4 import BeautifulSoup
from datetime import date
from pathlib import Path
from urllib.parse import quote_plus

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "jobs.csv"

KEYWORDS = [
    "Senior .NET Developer",
    "C# Developer",
    "Full Stack Developer .NET",
]

LOCATION = "United Kingdom"


def scrape_reed(keyword):
    search_keyword = quote_plus(keyword)
    search_location = quote_plus(LOCATION)

    url = f"https://www.reed.co.uk/jobs/{search_keyword}-jobs-in-{search_location}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=20)
    soup = BeautifulSoup(response.text, "lxml")

    jobs = []

    job_cards = soup.select("article")

    for card in job_cards:
        title_tag = card.find(["h2", "h3"])
        link_tag = card.find("a", href=True)

        if not title_tag or not link_tag:
            continue

        title = title_tag.get_text(strip=True)
        link = link_tag["href"]

        if link.startswith("/"):
            link = "https://www.reed.co.uk" + link

        text = card.get_text(" ", strip=True)

        jobs.append({
            "Date Found": date.today(),
            "Company": "",
            "Job Title": title,
            "Job Link": link,
            "Location": LOCATION,
            "Salary": "",
            "Work Mode": "",
            "Key Skills": keyword,
            "Match Score": "",
            "Status": "To Review",
            "CV Version": "",
            "Cover Letter": "",
            "Notes": text[:300]
        })

    return jobs


def save_jobs(jobs):
    DATA_DIR.mkdir(exist_ok=True)

    fieldnames = [
        "Date Found", "Company", "Job Title", "Job Link", "Location",
        "Salary", "Work Mode", "Key Skills", "Match Score", "Status",
        "CV Version", "Cover Letter", "Notes"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(jobs)


def main():
    all_jobs = []

    for keyword in KEYWORDS:
        print(f"Searching Reed for: {keyword}")
        jobs = scrape_reed(keyword)
        print(f"Found {len(jobs)} jobs")
        all_jobs.extend(jobs)

    save_jobs(all_jobs)
    print(f"Saved {len(all_jobs)} jobs to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()