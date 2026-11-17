
# GERMANY SCM & LOGISTICS JOB SCRAPER
# Job categories and search configuration

COUNTRY = "Germany"
COUNTRY_CODE = "DE"

POSTED_WITHIN_HOURS = 24

LANGUAGES = ["English", "German"]

EMPLOYMENT_TYPES = [
    "Internship",
    "Working Student",
    "Full-time",
    "Part-time",
    "Graduate",
    "Entry-level"
]

JOB_CATEGORIES = {
    "Procurement": [
        "Procurement",
        "Purchasing",
        "Buyer",
        "Junior Buyer",
        "Strategic Buyer",
        "Operational Buyer",
        "Einkauf",
        "Beschaffung",
        "Einkaufsassistent",
        "Strategischer Einkäufer",
        "Operativer Einkäufer"
    ],

    "Supply Chain": [
        "Supply Chain",
        "Supply Chain Management",
        "Supply Chain Analyst",
        "Supply Chain Coordinator",
        "Supply Chain Specialist",
        "Lieferkettenmanagement",
        "Supply Chain Planner"
    ],

    "Logistics": [
        "Logistics",
        "Logistics Coordinator",
        "Logistics Specialist",
        "Transport Planner",
        "Warehouse Operations",
        "Inbound Logistics",
        "Outbound Logistics",
        "Logistik",
        "Transportplanung",
        "Lagerlogistik"
    ],

    "Planning": [
        "Demand Planner",
        "Material Planner",
        "Production Planner",
        "Inventory Planner",
        "MRP Planner",
        "Demand Planning",
        "Materialplaner",
        "Produktionsplaner",
        "Bedarfsplaner"
    ],

    "Operations": [
        "Operations Coordinator",
        "Operations Analyst",
        "Operations Specialist",
        "Order Management",
        "Fulfilment",
        "Process Improvement",
        "Betriebsorganisation"
    ],

    "Supplier Management": [
        "Supplier Management",
        "Supplier Development",
        "Strategic Sourcing",
        "Category Management",
        "Lieferantenmanagement",
        "Lieferantenentwicklung"
    ],

    "Production": [
        "Production Planning",
        "Production Control",
        "Manufacturing Planning",
        "Fertigungsplanung",
        "Produktionssteuerung"
    ]
}

# Job portals and ATS platforms to integrate
JOB_SOURCES = [
    "Bundesagentur für Arbeit",
    "StepStone",
    "Indeed",
    "LinkedIn",
    "XING",
    "JOIN",
    "Jobware",
    "meinestadt.de",
    "Workday",
    "Personio",
    "SmartRecruiters",
    "Greenhouse",
    "Lever",
    "SAP SuccessFactors",
    "Recruitee",
    "Teamtailor",
    "Ashby",
    "Workable"
]

# Germany-wide search
LOCATION = "All Germany"

# Duplicate prevention
REMOVE_DUPLICATES = True

# Notification settings
NOTIFICATION_PLATFORM = "NTFY"

if __name__ == "__main__":
    print("Germany SCM & Logistics configuration loaded.")
    print("Categories:", len(JOB_CATEGORIES))
    print("Job keywords:", sum(len(v) for v in JOB_CATEGORIES.values()))
    print("Configured source platforms:", len(JOB_SOURCES))
    print("Freshness:", POSTED_WITHIN_HOURS, "hours")
