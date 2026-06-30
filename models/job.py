from dataclasses import dataclass
from datetime import date


@dataclass
class Job:
    title: str
    company: str
    location: str
    url: str

    salary: str = ""
    work_mode: str = ""
    description: str = ""

    match_score: int = 0
    apply_priority: str = "Low"

    date_found: str = str(date.today())