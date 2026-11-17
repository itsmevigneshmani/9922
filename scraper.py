
import json
import os
import requests

from datetime import datetime, timedelta, timezone
from pathlib import Path

from filters import match_job
from notifications import send_notification


API_URL = "https://rest.arbeitsagentur.de/jobboerse/jobsuche-service/pc/v4/jobs"

HEADERS = {
    "X-API-Key": "jobboerse-jobsuche",
    "User-Agent": "GermanyJobAlert/1.0"
}

SEARCH_TERMS = [
    "Supply Chain",
    "Procurement",
    "Purchasing",
    "Logistics",
    "Einkauf",
    "Logistik",
    "Material Planner",
    "Demand Planner",
    "Produktionsplanung",
    "Supply Chain Management",
    "Warehouse",
    "Transportplanung"
]

HISTORY_FILE = Path("data/sent_jobs.json")


def load_history():
    if HISTORY_FILE.exists():
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


def save_history(history):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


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

        return data.get("stellenangebote", [])

    except requests.RequestException as error:
        print(f"Source error for {keyword}: {error}")
        return []


def is_recent(job):
    posted = job.get("aktuelleVeroeffentlichungsdatum")

    if not posted:
        return False

    try:
        posted_date = datetime.fromisoformat(
            posted.replace("Z", "+00:00")
        )

        if posted_date.tzinfo is None:
            posted_date = posted_date.replace(tzinfo=timezone.utc)

        cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

        return posted_date >= cutoff

    except (ValueError, TypeError):
        return False


def normalise_job(raw):
    employer = raw.get("arbeitgeber") or {}

    location_data = raw.get("arbeitsort") or {}

    location = location_data.get("ort") or "Germany"

    return {
        "title": raw.get("titel", ""),
        "company": employer.get("name", "Unknown"),
        "location": location,
        "description": raw.get("stellenbeschreibung", ""),
        "url": raw.get("externeUrl", ""),
        "categories": []
    }


def main():
    print("Starting Germany SCM and Logistics scraper")

    history = load_history()
    sent_ids = set(history)

    new_jobs = []

    for keyword in SEARCH_TERMS:
        print(f"Searching: {keyword}")

        results = fetch_jobs(keyword)

        for raw in results:
            job = normalise_job(raw)

            job_id = str(raw.get("refnr") or job["url"])

            if not job_id or job_id in sent_ids:
                continue

            if not is_recent(raw):
                continue

            matched = match_job(job)

            if not matched:
                continue

            matched["id"] = job_id
            new_jobs.append(matched)

    unique_jobs = {
        job["id"]: job for job in new_jobs
    }

    sent_count = 0

    for job in unique_jobs.values():
        print("New job:", job["title"])

        if send_notification(job):
            sent_ids.add(job["id"])
            sent_count += 1

    save_history(sorted(sent_ids))

    print("Scraping completed.")
    print("New notifications sent:", sent_count)


if __name__ == "__main__":
    main()
