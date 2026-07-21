import sys
from bs4 import BeautifulSoup


def parse_job_html(file_path: str) -> dict:
    

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f, "html.parser")   # use "lxml" if installed, it's faster

    data = {}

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
    print("JOB TITLE:")
    print(data.get("job_title"))
    print("-" * 60)
    print("JOB LOCATION:")
    print(data.get("job_location"))
    print("-" * 60)
    print("JOB DESCRIPTION:")
    print(data.get("job_description"))
    print("=" * 60)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python job_parser.py <path_to_html_file>")
        sys.exit(1)

    html_path = sys.argv[1]
    job_data = parse_job_html(html_path)
    print_job(job_data)