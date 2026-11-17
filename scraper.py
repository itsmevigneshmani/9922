
import json
import requests

from datetime import datetime, timezone
from pathlib import Path

from filters import match_job
from notifications import send_notification


# ==========================================================
# CONFIGURATION
# ==========================================================

API_URL = (
    "https://rest.arbeitsagentur.de/"
    "jobboerse/jobsuche-service/pc/v4/jobs"
)

HEADERS = {
    "X-API-Key": "jobboerse-jobsuche",
    "User-Agent": "GermanyJobAlert/1.0"
}

# Search specifically for student opportunities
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
    "Werkstudent Qualitätsmanagement",
    "Werkstudent Projektmanagement",
    "Werkstudent Produktmanagement",
    "Praktikum Supply Chain",
    "Praktikum Einkauf",
    "Praktikum Logistik",
    "Praktikum Procurement",
    "Praktikum Operations",
    "Praktikum Materialplanung",
    "Praktikum Produktionsplanung",
    "Praktikum Transport",
    "Praktikum Supply Planning",
    "Internship Supply Chain",
    "Internship Procurement",
    "Internship Logistics",
    "Internship Operations",
    "Internship Purchasing",
    "Internship Production Planning",
    "Internship Material Management",
    "Internship Demand Planning",
    "Internship Project Management"
]

HISTORY_FILE = Path("data/sent_jobs.json")


# ==========================================================
# JOB HISTORY
# ==========================================================

def load_history():

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read job history.")
        return []


def save_history(history):

    HISTORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            sorted(history),
            file,
            indent=2,
            ensure_ascii=False
        )


# ==========================================================
# FETCH JOBS FROM FEDERAL EMPLOYMENT AGENCY
# ==========================================================

def fetch_jobs(keyword):

    params = {
        "was": keyword,
        "wo": "Deutschland",
        "angebotsart": "1",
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

        print(f"Found {len(jobs)} results for: {keyword}")

        return jobs

    except requests.RequestException as error:

        print(f"API error for {keyword}: {error}")

        return []


# ==========================================================
# NORMALISE JOB DATA
# ==========================================================

def normalise_job(raw):

    employer = raw.get("arbeitgeber") or {}

    location_data = raw.get("arbeitsort") or {}

    location_parts = [
        location_data.get("plz"),
        location_data.get("ort"),
        location_data.get("region")
    ]

    location = ", ".join(
        str(part) for part in location_parts if part
    ) or "Germany"

    # Preserve the original publication date.
    posted_at = (
        raw.get("aktuelleVeroeffentlichungsdatum")
        or raw.get("veroeffentlichungsdatum")
        or raw.get("veroeffentlichungszeitpunkt")
    )

    # Collect available employment information.
    employment_type = (
        raw.get("arbeitszeitmodell")
        or raw.get("befristung")
        or ""
    )

    return {
        "id": str(raw.get("refnr") or raw.get("externeUrl") or ""),
        "title": raw.get("titel", ""),
        "company": employer.get("name", "Unknown"),
        "location": location,
        "description": raw.get("stellenbeschreibung", ""),
        "url": raw.get("externeUrl", ""),
        "posted_at": posted_at,
        "employment_type": employment_type,
        "language": "Not specified",
        "categories": []
    }


# ==========================================================
# MAIN SCRAPER
# ==========================================================

def main():

    print("=" * 55)
    print("GERMANY SCM & LOGISTICS STUDENT JOB SCRAPER")
    print("=" * 55)

    history = load_history()

    sent_ids = set(history)

    discovered_jobs = {}

    total_collected = 0

    for keyword in SEARCH_TERMS:

        print(f"\nSearching: {keyword}")

        raw_jobs = fetch_jobs(keyword)

        for raw in raw_jobs:

            job = normalise_job(raw)

            job_id = job["id"]

            if not job_id:
                continue

            if job_id in sent_ids:
                continue

            # Pass publication date and employment information
            # to the student-job filter.
            matched = match_job(job)

            if not matched:
                continue

            matched["id"] = job_id

            discovered_jobs[job_id] = matched

        total_collected += len(raw_jobs)

    print("\nSearch completed.")

    print(
        "Unique matching student jobs:",
        len(discovered_jobs)
    )

    # ======================================================
    # SEND NTFY NOTIFICATIONS
    # ======================================================

    notification_count = 0

    for job_id, job in discovered_jobs.items():

        print("\nNew matching vacancy:")
        print("Title:", job["title"])
        print("Company:", job["company"])
        print("Location:", job["location"])
        print("Categories:", job["categories"])

        success = send_notification(job)

        if success:

            sent_ids.add(job_id)

            notification_count += 1

    # Save only successfully notified job IDs.
    save_history(sent_ids)

    print("\n" + "=" * 55)
    print("SCRAPING SUMMARY")
    print("=" * 55)

    print("Search terms:", len(SEARCH_TERMS))
    print("Raw results collected:", total_collected)
    print("Matching student jobs:", len(discovered_jobs))
    print("Notifications sent:", notification_count)

    print("Finished at:", datetime.now(timezone.utc).isoformat())

    print("=" * 55)


if __name__ == "__main__":
    main()
