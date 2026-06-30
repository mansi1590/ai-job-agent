from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
RESUME_DIR = BASE_DIR / "resumes"
COVER_LETTER_DIR = BASE_DIR / "cover_letters"

# Search Preferences
JOB_KEYWORDS = [
    "Senior .NET Developer",
    "Full Stack Developer",
    "C# Developer",
    ".NET Core",
    "ASP.NET Core",
]

LOCATIONS = [
    "Remote",
    "Warwick",
    "Coventry",
    "Leamington Spa",
    "Birmingham",
    "London",
]

MIN_SALARY = 55000

RESULTS_PER_SITE = 50