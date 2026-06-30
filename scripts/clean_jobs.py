import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
JOBS_FILE = BASE_DIR / "data" / "jobs.csv"

df = pd.read_csv(JOBS_FILE)

before = len(df)

df = df.drop_duplicates(subset=["Job Title", "Job Link"], keep="first")

after = len(df)

df.to_csv(JOBS_FILE, index=False, encoding="utf-8-sig")

print(f"Removed {before - after} duplicates")
print(f"Final jobs count: {after}")