
import re
from datetime import datetime, timezone, timedelta

from sources import (
    JOB_CATEGORIES,
    POSTED_WITHIN_HOURS,
)

# ==========================================================
# GERMANY SCM STUDENT JOB FILTER
# ==========================================================

# Only accept internships and working student positions.

ACCEPTED_EMPLOYMENT_TERMS = [
    "intern",
    "internship",
    "internship student",
    "working student",
    "werkstudent",
    "werkstudentin",
    "praktikum",
    "praktikant",
    "praktikantin",
    "pflichtpraktikum",
    "freiwilliges praktikum",
    "praxissemester",
    "student assistant",
    "student trainee",
    "studentische aushilfe",
    "studentische mitarbeiter",
]

# Exclude clearly unrelated roles based on their titles.

EXCLUDE_KEYWORDS = [
    "software engineer",
    "frontend developer",
    "backend developer",
    "sales representative",
    "marketing manager",
    "recruitment consultant",
    "accountant",
    "tax advisor",
]

# ==========================================================
# DATE HANDLING
# ==========================================================

def parse_posted_date(job):

    date_value = (
        job.get("posted_at")
        or job.get("posted_date")
        or job.get("date_posted")
        or job.get("published_at")
        or job.get("created_at")
    )

    if date_value is None:
        return None

    if isinstance(date_value, (int, float)):
        try:
            return datetime.fromtimestamp(
                date_value, timezone.utc
            )
        except (ValueError, OSError, OverflowError):
            return None

    if isinstance(date_value, datetime):
        if date_value.tzinfo is None:
            return date_value.replace(tzinfo=timezone.utc)
        return date_value.astimezone(timezone.utc)

    value = str(date_value).strip().lower()

    # Relative posting dates

    relative = re.search(
        r"(\d+)\s*(minute|min|hour|hr|day)s?\s*ago",
        value
    )

    if relative:
        amount = int(relative.group(1))
        unit = relative.group(2)

        if unit.startswith("min"):
            difference = timedelta(minutes=amount)
        elif unit.startswith("hour") or unit.startswith("hr"):
            difference = timedelta(hours=amount)
        else:
            difference = timedelta(days=amount)

        return datetime.now(timezone.utc) - difference

    if value in ["just now", "today"]:
        return datetime.now(timezone.utc)

    # ISO and common date formats

    try:
        parsed = datetime.fromisoformat(
            value.replace("z", "+00:00")
        )

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed.astimezone(timezone.utc)

    except ValueError:
        pass

    for date_format in [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d.%m.%Y",
        "%Y/%m/%d",
    ]:
        try:
            parsed = datetime.strptime(value, date_format)
            return parsed.replace(tzinfo=timezone.utc)
        except ValueError:
            continue

    return None


def is_recent_job(job):

    posted_date = parse_posted_date(job)

    # Do not accept jobs without a verifiable posting date.
    if posted_date is None:
        return False

    age = datetime.now(timezone.utc) - posted_date

    return timedelta(0) <= age <= timedelta(
        hours=POSTED_WITHIN_HOURS
    )


# ==========================================================
# EMPLOYMENT TYPE FILTER
# ==========================================================

def is_student_job(job):

    title = job.get("title", "")

    employment_type = (
        job.get("employment_type", "")
        or job.get("job_type", "")
        or ""
    )

    employment_types = job.get("employment_types", [])

    if isinstance(employment_types, str):
        employment_types = [employment_types]

    search_text = " ".join([
        str(title),
        str(employment_type),
        " ".join(str(x) for x in employment_types)
    ]).lower()

    # Exclude ordinary full-time positions.
    if re.search(r"\bfull[\s-]?time\b", search_text):
        return False

    # Accept only student or internship positions.
    return any(
        term in search_text
        for term in ACCEPTED_EMPLOYMENT_TERMS
    )


# ==========================================================
# RELEVANCE FILTER
# ==========================================================

def match_job(job):

    title = str(job.get("title", "") or "").strip()

    description = str(
        job.get("description", "") or ""
    )

    company = job.get("company", "Unknown")

    location = job.get("location", "Germany")

    url = job.get("url", "")

    if not title:
        return None

    title_lower = title.lower()

    # 1. Exclude unrelated job titles.

    if any(
        keyword in title_lower
        for keyword in EXCLUDE_KEYWORDS
    ):
        return None

    # 2. Only internships and working student roles.

    if not is_student_job(job):
        return None

    # 3. Enforce the 24-hour posting limit.

    if not is_recent_job(job):
        return None

    # 4. Match SCM and related job categories.

    text = (title + " " + description).lower()

    matched_categories = []

    for category, keywords in JOB_CATEGORIES.items():

        for keyword in keywords:

            if keyword.lower() in text:
                matched_categories.append(category)
                break

    if not matched_categories:
        return None

    # 5. Calculate relevance score.

    score = 0

    for category in matched_categories:

        for keyword in JOB_CATEGORIES[category]:

            keyword_lower = keyword.lower()

            if keyword_lower in title_lower:
                score += 10

            elif keyword_lower in description.lower():
                score += 2

    # 6. Return structured job information.

    return {
        "title": title,
        "company": company,
        "location": location,
        "url": url,
        "categories": matched_categories,
        "score": score,
        "employment_type": (
            job.get("employment_type")
            or job.get("job_type")
            or "Student / Internship"
        ),
        "posted_at": (
            job.get("posted_at")
            or job.get("posted_date")
            or job.get("date_posted")
            or job.get("published_at")
            or job.get("created_at")
        ),
        "language": job.get("language", "Not specified"),
    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("GERMANY SCM STUDENT JOB FILTER")
    print("=" * 50)

    print("Categories:", len(JOB_CATEGORIES))
    print("Posting limit:", POSTED_WITHIN_HOURS, "hours")

    test_job = {
        "title": "Working Student Supply Chain Management",
        "company": "Test Company",
        "location": "Munich, Germany",
        "employment_type": "Working Student",
        "posted_at": datetime.now(timezone.utc).isoformat(),
        "description": "Support procurement and logistics operations.",
        "url": "https://example.com/job"
    }

    result = match_job(test_job)

    if result:
        print("TEST PASSED")
        print("Matched title:", result["title"])
        print("Matched categories:", result["categories"])
        print("Relevance score:", result["score"])
    else:
        print("TEST FAILED")

    print("=" * 50)
