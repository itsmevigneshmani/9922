
import re
from datetime import datetime, timezone, timedelta

from sources import JOB_CATEGORIES, POSTED_WITHIN_HOURS

# ==========================================================
# STUDENT JOB FILTER
# ==========================================================

ACCEPTED_EMPLOYMENT_TERMS = [
    "intern", "internship", "working student",
    "werkstudent", "werkstudentin", "praktikum",
    "praktikant", "praktikantin", "pflichtpraktikum",
    "freiwilliges praktikum", "praxissemester",
    "student assistant", "student trainee",
    "studentische aushilfe", "studentische mitarbeiter",
]

EXCLUDE_KEYWORDS = [
    "software engineer", "frontend developer",
    "backend developer", "sales representative",
    "marketing manager", "recruitment consultant",
    "accountant", "tax advisor", "kommissionierer",
    "lagerhelfer", "warehouse operative",
    "warehouse worker", "order picker",
    "packer", "verpacker", "staplerfahrer",
    "gabelstaplerfahrer", "truck driver",
    "lkw fahrer", "delivery driver",
    "paketzusteller", "reinigungskraft",
]

# Core roles must dominate the results.
CORE_CATEGORIES = [
    "supply_chain",
    "logistics",
    "procurement",
    "planning",
    "inventory",
]

ADJACENT_CATEGORIES = [
    "project_management",
    "change_management",
    "business_operations",
    "operational_excellence",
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
        "%Y-%m-%d", "%d-%m-%Y",
        "%d.%m.%Y", "%Y/%m/%d",
    ]:
        try:
            parsed = datetime.strptime(value, date_format)
            return parsed.replace(tzinfo=timezone.utc)
        except ValueError:
            continue

    return None


def is_recent_job(job):
    posted_date = parse_posted_date(job)

    if posted_date is None:
        return False

    age = datetime.now(timezone.utc) - posted_date

    return timedelta(0) <= age <= timedelta(
        hours=POSTED_WITHIN_HOURS
    )


# ==========================================================
# STUDENT EMPLOYMENT FILTER
# ==========================================================

def is_student_job(job):
    title = str(job.get("title", ""))
    employment_type = str(
        job.get("employment_type", "")
        or job.get("job_type", "")
    )

    employment_types = job.get("employment_types", [])

    if isinstance(employment_types, str):
        employment_types = [employment_types]

    text = " ".join([
        title,
        employment_type,
        " ".join(str(x) for x in employment_types)
    ]).lower()

    if re.search(r"\bfull[\s-]?time\b", text):
        return False

    return any(
        term in text for term in ACCEPTED_EMPLOYMENT_TERMS
    )


# ==========================================================
# CATEGORY CLASSIFICATION
# ==========================================================

def classify_categories(title, description):
    title = title.lower()
    description = description.lower()

    core_matches = []
    adjacent_matches = []

    for category, keywords in JOB_CATEGORIES.items():

        title_match = any(
            keyword.lower() in title for keyword in keywords
        )

        description_match = any(
            keyword.lower() in description
            for keyword in keywords
        )

        if title_match or description_match:

            if category in CORE_CATEGORIES:
                core_matches.append(category)

            elif category in ADJACENT_CATEGORIES:
                adjacent_matches.append(category)

    return core_matches, adjacent_matches


# ==========================================================
# RELEVANCE SCORING
# ==========================================================

def calculate_score(title, description, categories):
    title = title.lower()
    description = description.lower()

    score = 0

    for category in categories:
        keywords = JOB_CATEGORIES.get(category, [])

        for keyword in keywords:
            keyword = keyword.lower()

            if keyword in title:
                score += 12
            elif keyword in description:
                score += 2

    # Relevant SCM tools
    tools = [
        "sap", "sap mm", "sap s/4hana",
        "erp", "excel", "power bi",
        "demand planning", "inventory",
        "forecasting", "supplier management",
    ]

    for tool in tools:
        if tool in title or tool in description:
            score += 3

    return score


# ==========================================================
# MAIN JOB MATCHING
# ==========================================================

def match_job(job):

    title = str(job.get("title", "") or "").strip()

    description = str(
        job.get("description", "") or ""
    )

    if not title:
        return None

    title_lower = title.lower()

    # Exclude irrelevant operational roles.
    if any(
        keyword in title_lower
        for keyword in EXCLUDE_KEYWORDS
    ):
        return None

    # Student roles only.
    if not is_student_job(job):
        return None

    # Recent jobs only.
    if not is_recent_job(job):
        return None

    core_matches, adjacent_matches = classify_categories(
        title, description
    )

    # Adjacent roles must have an explicit SCM connection.
    if not core_matches:
        return None

    # Prefer core SCM categories.
    categories = core_matches + adjacent_matches

    score = calculate_score(
        title, description, core_matches
    )

    return {
        "title": title,
        "company": job.get("company", "Unknown"),
        "location": job.get("location", "Germany"),
        "url": job.get("url", ""),
        "categories": categories,
        "score": score,
        "role_group": "core",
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
        "description": (
            "Support procurement, inventory and logistics operations."
        ),
        "url": "https://example.com/job"
    }

    result = match_job(test_job)

    if result:
        print("TEST PASSED")
        print("Title:", result["title"])
        print("Categories:", result["categories"])
        print("Score:", result["score"])
    else:
        print("TEST FAILED")

    print("=" * 50)
