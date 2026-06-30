# AI Job Agent

This project provides a simple starting point for an AI-powered job application workflow. It includes configuration helpers, dependency management, and folders for resumes, cover letters, and data inputs.

## Project structure

- `config.py` – central configuration for environment variables and directories
- `requirements.txt` – Python dependencies for the project
- `resumes/` – place resume PDFs or text files here
- `cover_letters/` – generated cover letters will be written here
- `data/` – job descriptions and supporting data files
- `scripts/` – add automation scripts here

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root with your settings:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   ```
4. Add your resume files to the `resumes/` folder and any job-related data to `data/`.

## Notes

The repository currently contains the project scaffolding needed to build an AI job application assistant. Add your generation logic, prompt templates, and automation scripts in the `scripts/` directory as the workflow develops.
