import pandas as pd
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).resolve().parent.parent
JOBS_FILE = BASE_DIR / "data" / "jobs.csv"


def main():
    df = pd.read_csv(JOBS_FILE)
    job_url = df.iloc[0]["Job Link"]

    print("Opening:", job_url)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(job_url, wait_until="domcontentloaded", timeout=90000)
        page.wait_for_timeout(5000)
        print("=" * 80)
        print("PAGE TITLE:", page.title())
        print("CURRENT URL:", page.url)
        print("=" * 80)

        body = page.locator("body").inner_text()

        print(body[:3000])

        input("\nPress Enter to close...")
        browser.close()


if __name__ == "__main__":
    main()