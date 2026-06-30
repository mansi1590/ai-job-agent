import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from models.job import Job


class ReedScraper:
    def __init__(self):
        self.base_url = "https://www.reed.co.uk/jobs"
        self.location = "United Kingdom"

    def search(self, keyword):
        search_keyword = quote_plus(keyword)
        search_location = quote_plus(self.location)

        url = f"{self.base_url}/{search_keyword}-jobs-in-{search_location}"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=20)
        soup = BeautifulSoup(response.text, "lxml")

        jobs = []

        for card in soup.select("article"):
            title_tag = card.find(["h2", "h3"])
            link_tag = card.find("a", href=True)

            if not title_tag or not link_tag:
                continue

            title = title_tag.get_text(strip=True)
            link = link_tag["href"]

            if link.startswith("/"):
                link = "https://www.reed.co.uk" + link

            job = Job(
                title=title,
                company="",
                location=self.location,
                url=link,
                description=card.get_text(" ", strip=True)
            )

            jobs.append(job)

        return jobs