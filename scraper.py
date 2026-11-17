
import json
import requests

from pathlib import Path
from filters import match_job
from notifications import send_notification


# Bundesagentur für Arbeit Jobsuche API
API_URL = (
    "https://rest.arbeitsagentur.de/"
    "jobboerse/jobsuche-service/pc/v6/jobs"
)

HEADERS = {
    "X-API-Key": "jobboerse-jobsuche",
    "User-Agent": "Mozilla/5.0 GermanyJobAlert/1.0",
    "Accept": "application/json"
}

# Search across relevant student job titles
SEARCH_TERMS = [
    "Werkstudent Supply Chain",
    "Werkstudent Einkauf",
    "Werkstudent Logistik",
    "Werkstudent Procurement",
    "Werkstudent Operations",
    "Werkstudent Materialplanung",
    "Werkstudent Produktionsplanung",
    "Werkstudent Transport",
    "Werkstudent Supply Planning",
    "Werkstudent Demand Planning",
    "Praktikum Supply Chain",
    "Praktikum Einkauf",
    "Praktikum Logistik",
    "Praktikum Procurement",
    "Praktikum Operations",
    "Praktikum Materialplanung",
    "Praktikum Produktionsplanung",
    "Internship Supply Chain",
    "Internship Procurement",
    "Internship Logistics",
    "Internship Operations",
    "Internship Purchasing",
    "Internship Planning"
]

HISTORY_FILE = Path("data/sent_jobs.json")


def load_history():
    """Load previously notified job IDs."""

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_history(history):
    """Save notified job IDs."""

    HISTORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


def fetch_jobs(keyword):
    """Search both employment and internship listings."""

    all_jobs = []

    for job_type in [1, 34]:

        params = {
            "was": keyword,
            "wo": "Deutschland",
            "angebotsart": job_type,
            "veroeffentlichtseit": 1,
            "page": 1,
            "size": 100
        }

        try:
            response = requests.get(
                API_URL,
                headers=HEADERS,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            jobs = data.get("stellenangebote", [])

            if not isinstance(jobs, list):
                print("Unexpected API response format.")
                continue

            all_jobs.extend(jobs)

            print(
                f"Job type {job_type}: "
                f"{len(jobs)} results for {keyword}"
            )

        except requests.exceptions.RequestException as error:
            print(
                f"API error for {keyword}, "
                f"job type {job_type}: {error}"
            )

        except ValueError as error:
            print(f"Invalid API response: {error}")

    return all_jobs


def normalise_job(raw):
    """Convert an API result into the format used by filters.py."""

    location_data = raw.get("arbeitsort") or {}

    if not isinstance(location_data, dict):
        location_data = {}

    company = raw.get("arbeitgeber") or "Unknown"

    posted_at = (
        raw.get("aktuelleVeroeffentlichungsdatum")
        or raw.get("veroeffentlichungsdatum")
        or raw.get("modifikationsTimestamp")
    )

    title = (
        raw.get("titel")
        or raw.get("stellenangebotsTitel")
        or raw.get("beruf")
        or ""
    )

    description = (
        raw.get("stellenbeschreibung")
        or raw.get("beruf")
        or ""
    )

    return {
        "id": str(
            raw.get("refnr")
            or raw.get("referenznummer")
            or raw.get("externeUrl")
            or ""
        ),

        "title": title,

        "company": company,

        "location": (
            location_data.get("ort")
            or location_data.get("region")
            or "Germany"
        ),

        "description": description,

        "url": raw.get("externeUrl") or "",

        "posted_at": posted_at,

        "employment_type": "",

        "language": "Not specified",

        "categories": []
    }


def main():

    print("=" * 60)
    print("GERMANY SCM & LOGISTICS STUDENT JOB SCRAPER")
    print("=" * 60)

    history = set(load_history())

    new_job_ids = set(history)

    found_count = 0
    matched_count = 0
    notified_count = 0
    api_success_count = 0

    jobs_to_notify = []

    for keyword in SEARCH_TERMS:

        print(f"\nSearching: {keyword}")

        results = fetch_jobs(keyword)

        if results:
            api_success_count += 1

        found_count += len(results)

        for raw in results:

            job = normalise_job(raw)

            job_id = job["id"]

            if not job_id:
                continue

            if job_id in new_job_ids:
                continue

            matched_job = match_job(job)

            if not matched_job:
                continue

            matched_count += 1

            new_job_ids.add(job_id)

            jobs_to_notify.append(matched_job)

            print(
                "MATCHED: "
                f"{matched_job.get('title', 'Unknown')} "
                f"| {matched_job.get('company', 'Unknown')}"
            )

    print("\n" + "=" * 60)
    print("SCRAPER SUMMARY")
    print("=" * 60)

    print(f"Search terms: {len(SEARCH_TERMS)}")
    print(f"Successful searches with results: {api_success_count}")
    print(f"Raw results collected: {found_count}")
    print(f"Matching student jobs: {matched_count}")

    for job in jobs_to_notify:

        try:
            result = send_notification(job)

            if result:
                notified_count += 1

        except Exception as error:
            print(f"Notification error: {error}")

    save_history(sorted(new_job_ids))

    print(f"Notifications sent: {notified_count}")
    print("Job history saved.")
    print("=" * 60)


if __name__ == "__main__":
    main()
