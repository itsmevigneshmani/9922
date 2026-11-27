
import re

CORE_CATEGORIES = {
    "supply_chain": [
        "supply chain", "supply chain management",
        "supply chain planning", "s&op", "ibp",
        "supply planning", "supply chain operations"
    ],
    "logistics": [
        "logistics", "logistik", "transportlogistik",
        "inbound logistics", "outbound logistics",
        "distributionslogistik", "logistikplanung",
        "materialfluss", "freight management"
    ],
    "procurement": [
        "procurement", "purchasing", "einkauf",
        "beschaffung", "global sourcing",
        "supplier management", "lieferantenmanagement"
    ],
    "planning": [
        "materialplanung", "material planning",
        "production planning", "produktionsplanung",
        "produktionssteuerung", "bedarfsplanung",
        "demand planning", "disposition"
    ],
    "inventory_operations": [
        "inventory management", "bestandsmanagement",
        "operations management", "replenishment",
        "warehouse planning", "lagerplanung",
        "kapazitätsplanung"
    ]
}

ADJACENT_TERMS = [
    "project management",
    "projektmanagement",
    "change management",
    "operational excellence",
    "process improvement",
    "prozessoptimierung",
    "business operations"
]

STUDENT_ROLE_TERMS = [
    "werkstudent", "working student",
    "student assistant", "studentische aushilfe",
    "praktikum", "praktikant", "praktikantin",
    "internship", "intern", "pflichtpraktikum",
    "freiwilliges praktikum", "praxissemester"
]

NEGATIVE_TERMS = [
    "kommissionierer", "kommissionierung",
    "lagerhelfer", "warehouse operative",
    "warehouse worker", "order picker",
    "packer", "verpacker", "staplerfahrer",
    "gabelstaplerfahrer", "truck driver",
    "lkw fahrer", "delivery driver",
    "paketzusteller", "reinigungskraft",
    "kassierer", "produktionshelfer"
]


def normalise(text):
    return re.sub(r"\s+", " ", str(text or "").lower()).strip()


def contains_term(text, terms):
    return [term for term in terms if normalise(term) in text]


def evaluate_job(job):
    title = normalise(job.get("title"))
    description = normalise(job.get("description"))
    combined = title + " " + description

    if contains_term(title, NEGATIVE_TERMS):
        return None

    if not contains_term(combined, STUDENT_ROLE_TERMS):
        return None

    matched_categories = []

    for category, keywords in CORE_CATEGORIES.items():
        if contains_term(title, keywords):
            matched_categories.append(category)

    if not matched_categories:
        for category, keywords in CORE_CATEGORIES.items():
            if contains_term(description, keywords):
                matched_categories.append(category)

    adjacent_matches = contains_term(combined, ADJACENT_TERMS)

    if not matched_categories:
        return None

    category = matched_categories[0]

    score = 0
    score += 40 if contains_term(title, CORE_CATEGORIES[category]) else 20
    score += 20 if contains_term(description, CORE_CATEGORIES[category]) else 0
    score += 25 if contains_term(title, ["werkstudent", "working student"]) else 15
    score += 10 if "sap" in combined or "erp" in combined else 0
    score += 5 if "power bi" in combined or "excel" in combined else 0

    job["score"] = score
    job["category"] = category
    job["job_type"] = "core"

    return job
