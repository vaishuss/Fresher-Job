"""
job_parser.py
-------------
Extracts Job Title, Job Description, and Job Location from saved
Freshersworld.com job-listing HTML page(s) using BeautifulSoup.

Works two ways:

1) Single file -> prints the result to the screen
       python job_parser.py path/to/job_page.html

2) Folder of files -> parses every .html file in the folder and
   writes them all into one CSV file
       python job_parser.py path/to/folder_of_html_files --csv jobs.csv

Requires:
    pip install beautifulsoup4 lxml
"""

import sys
import os
import csv
import argparse
from bs4 import BeautifulSoup


def parse_job_html(file_path: str) -> dict:
    """Parse a single job listing HTML file and return title, description, location."""

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f, "html.parser")   # use "lxml" if installed, it's faster

    data = {"source_file": os.path.basename(file_path)}

    # ---- Job Title ----
    # The title lives inside: <div class="job-title"><h1>...</h1></div>
    title_tag = soup.find("h1")
    data["job_title"] = title_tag.get_text(strip=True) if title_tag else None

    # ---- Job Description ----
    # The description lives inside: <div class="job-desc">...</div>
    desc_tag = soup.find("div", class_="job-desc")
    data["job_description"] = desc_tag.get_text(separator="\n", strip=True) if desc_tag else None

    # ---- Job Location ----
    # The short location summary lives inside:
    # <span class="job-location">Delhi,Bangalore,Mumbai</span>
    location_tag = soup.find("span", class_="job-location")
    data["job_location"] = location_tag.get_text(strip=True) if location_tag else None

    return data


def print_job(data: dict) -> None:
    print("=" * 60)
    print("SOURCE FILE:", data.get("source_file"))
    print("-" * 60)
    print("JOB TITLE:")
    print(data.get("job_title"))
    print("-" * 60)
    print("JOB LOCATION:")
    print(data.get("job_location"))
    print("-" * 60)
    print("JOB DESCRIPTION:")
    print(data.get("job_description"))
    print("=" * 60)


def parse_folder(folder_path: str) -> list:
    """Parse every .html file in a folder and return a list of dicts."""
    results = []
    for filename in sorted(os.listdir(folder_path)):
        if filename.lower().endswith(".html") or filename.lower().endswith(".htm"):
            full_path = os.path.join(folder_path, filename)
            try:
                results.append(parse_job_html(full_path))
            except Exception as e:
                print(f"⚠️  Skipped {filename}: {e}")
    return results


def write_csv(rows: list, csv_path: str) -> None:
    fieldnames = ["source_file", "job_title", "job_location", "job_description"]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    print(f"\n✅ Saved {len(rows)} job(s) to {csv_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract job title, description, and location from Freshersworld HTML pages.")
    parser.add_argument("path", help="Path to a single .html file OR a folder containing multiple .html files")
    parser.add_argument("--csv", help="Optional: output CSV file path when processing a folder", default=None)
    args = parser.parse_args()

    if os.path.isdir(args.path):
        jobs = parse_folder(args.path)
        if args.csv:
            write_csv(jobs, args.csv)
        else:
            for job in jobs:
                print_job(job)
    elif os.path.isfile(args.path):
        job_data = parse_job_html(args.path)
        if args.csv:
            write_csv([job_data], args.csv)
        else:
            print_job(job_data)
    else:
        print(f"Path not found: {args.path}")
        sys.exit(1)