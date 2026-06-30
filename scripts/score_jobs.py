import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

BASE_DIR = Path(__file__).resolve().parent

try:
    from config import settings
except Exception:  # pragma: no cover - defensive fallback
    class _Settings:
        DATA_DIR = BASE_DIR / "data"
        RESUMES_DIR = BASE_DIR / "resumes"

    settings = _Settings()

DEFAULT_JOBS_FILE = settings.DATA_DIR / "jobs.json"
DEFAULT_RESUME_FILE = settings.RESUMES_DIR / "resume.txt"


def normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def load_jobs(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []

    content = path.read_text(encoding="utf-8")
    data = json.loads(content)
    if isinstance(data, dict):
        return data.get("jobs", [])
    if isinstance(data, list):
        return data
    return []


def read_resume_text(path: Path) -> str:
    if not path.exists():
        return ""

    if path.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            return ""

        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    return path.read_text(encoding="utf-8")


def score_job(job: Dict[str, Any], resume_text: str) -> Tuple[int, List[str]]:
    resume_tokens = set(normalize_text(resume_text).split())
    job_text = " ".join(
        [
            job.get("title", ""),
            job.get("description", ""),
            " ".join(job.get("skills", [])),
        ]
    )
    job_tokens = set(normalize_text(job_text).split())
    overlap = sorted(resume_tokens & job_tokens)
    return len(overlap), overlap


def rank_jobs(jobs: List[Dict[str, Any]], resume_text: str, limit: int = 5) -> List[Tuple[int, List[str], Dict[str, Any]]]:
    scored = []
    for job in jobs:
        score, matches = score_job(job, resume_text)
        if score > 0:
            scored.append((score, matches, job))

    scored.sort(key=lambda item: (-item[0], item[2].get("title", "")))
    return scored[:limit]


def main() -> None:
    parser = argparse.ArgumentParser(description="Score jobs against a resume")
    parser.add_argument("--jobs-file", default=str(DEFAULT_JOBS_FILE), help="path to a JSON jobs file")
    parser.add_argument("--resume-file", default=str(DEFAULT_RESUME_FILE), help="path to a resume text or PDF file")
    parser.add_argument("--limit", type=int, default=5, help="number of top jobs to print")
    args = parser.parse_args()

    jobs_path = Path(args.jobs_file)
    resume_path = Path(args.resume_file)
    jobs = load_jobs(jobs_path)
    resume_text = read_resume_text(resume_path)

    if not jobs:
        print("No jobs were found to score.")
        return

    ranked = rank_jobs(jobs, resume_text, limit=args.limit)
    if not ranked:
        print("No job matches were found for this resume.")
        return

    print("Top matching jobs:")
    for index, (score, matches, job) in enumerate(ranked, start=1):
        print(f"{index}. {job.get('title', 'Untitled')} @ {job.get('company', 'Unknown')} (score: {score})")
        if matches:
            print(f"   Matches: {', '.join(matches)}")
        if job.get("description"):
            print(f"   Description: {job['description']}")


if __name__ == "__main__":
    main()
