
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


# Search terms for student jobs and internships
SEARCH_TERMS = [
    "Werkstudent",
    "Werkstudentin",
    "Praktikum",
    "Praktikant",
    "Praktikantin",
    "Internship",
    "Intern",
    "Working Student"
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
    """Search regular employment and internship listings."""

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

            # Current API response uses ergebnisliste
            jobs = data.get("ergebnisliste", [])

            if not isinstance(jobs, list):
                print("Unexpected API response format.")
                print("Available response keys:", list(data.keys()))
                continue

            total_available = data.get("maxErgebnisse", "Unknown")

            print(
                f"Job type {job_type}: "
                f"{len(jobs)} results returned "
                f"(total available: {total_available}) "
                f"for {keyword}"
            )

            all_jobs.extend(jobs)

        except requests.exceptions.RequestException as error:
            print(f"API error for {keyword}: {error}")

        except ValueError as error:
            print(f"Invalid API response: {error}")

    return all_jobs


def normalise_job(raw):
    """Convert API results into the format used by filters.py."""

    locations = raw.get("stellenlokationen") or []

    location = "Germany"

    if isinstance(locations, list) and locations:

        first_location = locations[0]

        if isinstance(first_location, dict):

            address = first_location.get("adresse") or {}

            if isinstance(address, dict):
                location = (
                    address.get("ort")
                    or address.get("region")
                    or first_location.get("ort")
                    or "Germany"
                )
            else:
                location = (
                    first_location.get("ort")
                    or "Germany"
                )

    company = (
        raw.get("firma")
        or raw.get("arbeitgeber")
        or "Unknown"
    )

    if isinstance(company, dict):
        company = company.get("name", "Unknown")

    publication_period = (
        raw.get("veroeffentlichungszeitraum") or {}
    )

    if not isinstance(publication_period, dict):
        publication_period = {}

    posted_at = (
        raw.get("datumErsteVeroeffentlichung")
        or raw.get("aktuelleVeroeffentlichungsdatum")
        or publication_period.get("von")
        or raw.get("aenderungsdatum")
        or raw.get("modifikationsTimestamp")
    )

    title = (
        raw.get("stellenangebotsTitel")
        or raw.get("titel")
        or raw.get("beruf")
        or ""
    )

    description = (
        raw.get("stellenangebotsBeschreibung")
        or raw.get("stellenbeschreibung")
        or ""
    )

    reference = (
        raw.get("referenznummer")
        or raw.get("refnr")
        or ""
    )

    return {
        "id": str(reference),

        "title": title,

        "company": company,

        "location": location,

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

    successful_searches = 0
    found_count = 0
    matched_count = 0
    notified_count = 0

    jobs_to_notify = []

    for keyword in SEARCH_TERMS:

        print(f"\nSearching: {keyword}")

        results = fetch_jobs(keyword)

        successful_searches += 1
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

            jobs_to_notify.append(
                (job_id, matched_job)
            )

            print(
                "MATCHED: "
                f"{matched_job.get('title', 'Unknown')} "
                f"| {matched_job.get('company', 'Unknown')}"
            )

    print("\n" + "=" * 60)
    print("SCRAPER SUMMARY")
    print("=" * 60)

    print(f"Search terms: {len(SEARCH_TERMS)}")
    print(f"Search terms processed: {successful_searches}")
    print(f"Raw vacancies collected: {found_count}")
    print(f"Matching student jobs: {matched_count}")

    for job_id, job in jobs_to_notify:

        try:
            result = send_notification(job)

            if result:
                notified_count += 1
                new_job_ids.add(job_id)

        except Exception as error:
            print(f"Notification error: {error}")

    save_history(sorted(new_job_ids))

    print(f"Notifications sent: {notified_count}")
    print("Job history saved.")

    print("=" * 60)


if __name__ == "__main__":
    main()
