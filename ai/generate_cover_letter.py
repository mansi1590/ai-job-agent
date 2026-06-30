import argparse
import json
from pathlib import Path
from typing import Any, Dict, Optional

BASE_DIR = Path(__file__).resolve().parent

try:
    from config import settings
except Exception:  # pragma: no cover - defensive fallback
    class _Settings:
        RESUMES_DIR = BASE_DIR / "resumes"
        COVER_LETTERS_DIR = BASE_DIR / "cover_letters"

    settings = _Settings()

DEFAULT_RESUME_FILE = settings.RESUMES_DIR / "resume.txt"
DEFAULT_OUTPUT_DIR = settings.COVER_LETTERS_DIR


def load_job(job_file: Path) -> Dict[str, Any]:
    if not job_file.exists():
        return {
            "title": "Software Engineer",
            "company": "Example Corp",
            "description": "Build useful software products and delight users.",
            "skills": ["Python", "Problem solving"],
        }

    data = json.loads(job_file.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "job" in data:
        return data["job"]
    if isinstance(data, dict):
        return data
    return {}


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


def build_template(job: Dict[str, Any], resume_text: str) -> str:
    company = job.get("company", "the company")
    title = job.get("title", "this opportunity")
    skills = ", ".join(job.get("skills", [])[:4]) or "relevant technical skills"

    return f"""Dear Hiring Manager,

I am excited to apply for the {title} position at {company}. My background and experience align well with the role, especially in {skills}. I would welcome the opportunity to discuss how I can contribute to your team and support your goals.

My resume highlights a strong record of solving problems, learning quickly, and working effectively with stakeholders. I am especially interested in this opportunity because it combines meaningful technical work with the chance to create measurable impact.

Thank you for your time and consideration. I look forward to the possibility of speaking with you further.

Sincerely,
Your Name
"""


def generate_with_openai(job: Dict[str, Any], resume_text: str, api_key: Optional[str], model: str) -> str:
    if not api_key:
        return build_template(job, resume_text)

    try:
        from openai import OpenAI
    except ImportError:
        return build_template(job, resume_text)

    client = OpenAI(api_key=api_key)
    prompt = (
        "Write a concise cover letter for the following job description and resume. "
        f"Job: {json.dumps(job, ensure_ascii=False)}\nResume: {resume_text[:5000]}"
    )
    response = client.responses.create(model=model, input=[{"role": "user", "content": prompt}])
    return getattr(response, "output_text", "") or build_template(job, resume_text)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a cover letter from a job and resume")
    parser.add_argument("--job-file", default=str(BASE_DIR / "data" / "job.json"), help="path to a JSON job description")
    parser.add_argument("--resume-file", default=str(DEFAULT_RESUME_FILE), help="path to a resume text or PDF file")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT_DIR / "cover_letter.txt"), help="where to save the cover letter")
    parser.add_argument("--model", default="gpt-4o-mini", help="OpenAI model name")
    args = parser.parse_args()

    job_file = Path(args.job_file)
    resume_file = Path(args.resume_file)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    job = load_job(job_file)
    resume_text = read_resume_text(resume_file)
    api_key = None
    if hasattr(settings, "OPENAI_API_KEY"):
        api_key = getattr(settings, "OPENAI_API_KEY", "")

    letter = generate_with_openai(job, resume_text, api_key, args.model)
    output_path.write_text(letter, encoding="utf-8")
    print(f"Cover letter saved to {output_path}")


if __name__ == "__main__":
    main()
