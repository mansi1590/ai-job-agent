from scrapers.reed import ReedScraper
from storage.database import create_tables, insert_job


KEYWORDS = [
    "Senior .NET Developer",
    "C# Developer",
    "Full Stack Developer .NET",
]


def main():
    create_tables()

    scraper = ReedScraper()

    total = 0

    for keyword in KEYWORDS:
        print(f"Searching Reed for: {keyword}")
        jobs = scraper.search(keyword)

        for job in jobs:
            insert_job(job)

        print(f"Found {len(jobs)} jobs")
        total += len(jobs)

    print(f"Finished. {total} jobs processed.")


if __name__ == "__main__":
    main()