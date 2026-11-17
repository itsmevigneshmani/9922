
import re
from sources import JOB_CATEGORIES

# Words that usually indicate unrelated vacancies
EXCLUDE_KEYWORDS = [
    "software engineer",
    "frontend developer",
    "backend developer",
    "sales representative",
    "marketing manager",
    "recruitment consultant",
    "accountant",
    "tax advisor"
]

# Check whether a job is relevant
def match_job(job):
    title = job.get("title", "")
    description = job.get("description", "")

    text = (title + " " + description).lower()

    # Reject clearly unrelated jobs
    if any(word in text for word in EXCLUDE_KEYWORDS):
        return None

    matched_categories = []

    # Search through our configured job categories
    for category, keywords in JOB_CATEGORIES.items():
        for keyword in keywords:
            if keyword.lower() in text:
                matched_categories.append(category)
                break

    if not matched_categories:
        return None

    # Calculate a simple relevance score
    score = 0

    title_lower = title.lower()

    for category in matched_categories:
        for keyword in JOB_CATEGORIES[category]:
            if keyword.lower() in title_lower:
                score += 10
            elif keyword.lower() in description.lower():
                score += 2

    return {
        "title": title,
        "company": job.get("company", "Unknown"),
        "location": job.get("location", "Germany"),
        "url": job.get("url", ""),
        "categories": matched_categories,
        "score": score
    }


if __name__ == "__main__":
    print("SCM and Logistics job filter loaded.")
    print("Categories available:", len(JOB_CATEGORIES))
