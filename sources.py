
# ==========================================================
# GERMANY SCM, PROCUREMENT & LOGISTICS STUDENT JOB SCRAPER
# ==========================================================

COUNTRY = "Germany"
COUNTRY_CODE = "DE"
LOCATION = "All Germany"

POSTED_WITHIN_HOURS = 24

LANGUAGES = ["English", "German"]

# ==========================================================
# EMPLOYMENT TYPES
# ==========================================================

EMPLOYMENT_TYPES = [
    "Internship",
    "Intern",
    "Working Student",
    "Werkstudent",
    "Werkstudentin",
    "Praktikum",
    "Praktikant",
    "Praktikantin",
    "Pflichtpraktikum",
    "Freiwilliges Praktikum",
    "Praxissemester",
    "Student Assistant",
    "Student Trainee",
    "Studentische Aushilfe",
]

# ==========================================================
# JOB CATEGORIES
# IMPORTANT: Category keys must match filters.py
# ==========================================================

JOB_CATEGORIES = {

    # CORE CATEGORY 1: SUPPLY CHAIN

    "supply_chain": [
        "Supply Chain",
        "Supply Chain Management",
        "Supply Chain Planning",
        "Supply Chain Operations",
        "Supply Chain Analyst",
        "Supply Chain Coordinator",
        "Supply Chain Development",
        "Supply Chain Excellence",
        "Supply Chain Transformation",
        "Supply Chain Visibility",
        "Supply Chain Intern",
        "Supply Chain Working Student",
        "End-to-End Supply Chain",
        "Global Supply Chain",
        "International Supply Chain",
        "S&OP",
        "IBP",
        "Sales and Operations Planning",
        "Lieferkettenmanagement",
        "Lieferkettenplanung",
        "Supply Chain Controlling",
        "Supply Chain Reporting",
        "Food Supply Chain",
        "Retail Supply Chain",
        "FMCG Supply Chain",
        "Cold Chain",
        "Kühlkettenlogistik",
    ],

    # CORE CATEGORY 2: LOGISTICS

    "logistics": [
        "Logistics",
        "Logistik",
        "Logistikmanagement",
        "Logistics Management",
        "Logistics Planning",
        "Logistics Coordinator",
        "Logistics Analyst",
        "Logistics Operations",
        "Inbound Logistics",
        "Outbound Logistics",
        "Transport Logistics",
        "Transportlogistik",
        "Distributionslogistik",
        "Lagerlogistik",
        "Logistikplanung",
        "Logistiksteuerung",
        "Materialflussplanung",
        "Material Flow",
        "Freight Management",
        "Transport Management",
        "Shipping",
        "Versandplanung",
        "Spedition",
        "Warehouse Planning",
        "Warehouse Management",
        "Distribution Planning",
        "International Logistics",
        "Food Logistics",
        "Lebensmittellogistik",
    ],

    # CORE CATEGORY 3: PROCUREMENT

    "procurement": [
        "Procurement",
        "Purchasing",
        "Einkauf",
        "Beschaffung",
        "Strategic Procurement",
        "Operational Procurement",
        "Strategischer Einkauf",
        "Operativer Einkauf",
        "Global Sourcing",
        "Strategic Sourcing",
        "Category Management",
        "Supplier Management",
        "Supplier Development",
        "Supplier Performance",
        "Lieferantenmanagement",
        "Lieferantenentwicklung",
        "Einkaufsmanagement",
        "Einkaufsassistenz",
        "Einkaufscontrolling",
        "Junior Buyer",
        "Assistant Buyer",
        "Procurement Assistant",
        "Purchasing Assistant",
        "Projekteinkauf",
        "Indirect Procurement",
        "Direct Procurement",
        "Food Procurement",
        "Nachhaltige Beschaffung",
    ],

    # CORE CATEGORY 4: MATERIAL & PRODUCTION PLANNING

    "planning": [
        "Material Planning",
        "Material Management",
        "Material Planner",
        "Material Requirements Planning",
        "Materialwirtschaft",
        "Materialplanung",
        "Materialdisposition",
        "Disposition",
        "Demand Planning",
        "Demand Planner",
        "Bedarfsplanung",
        "Absatzplanung",
        "Supply Planning",
        "Production Planning",
        "Produktionsplanung",
        "Produktionssteuerung",
        "Production Control",
        "Production Coordination",
        "Fertigungsplanung",
        "Fertigungssteuerung",
        "Produktionslogistik",
        "Forecasting",
        "Replenishment Planning",
        "Capacity Planning",
        "Kapazitätsplanung",
        "MRP",
    ],

    # CORE CATEGORY 5: INVENTORY & OPERATIONS

    "inventory": [
        "Inventory Management",
        "Inventory Control",
        "Inventory Planning",
        "Stock Management",
        "Stock Controller",
        "Bestandsmanagement",
        "Bestandsplanung",
        "Bestandskontrolle",
        "Lagerbestand",
        "Inventory Analyst",
        "Warehouse Inventory",
        "Order Management",
        "Fulfilment",
        "Operations Management",
        "Operations Coordinator",
        "Operations Analyst",
        "Operations Planning",
        "Operational Management",
        "Betriebsorganisation",
    ],

    # ADJACENT CATEGORY 1: PROJECT MANAGEMENT
    # Only relevant when connected to a core SCM category.

    "project_management": [
        "Supply Chain Project Management",
        "Supply Chain Project",
        "Procurement Project Management",
        "Procurement Project",
        "Logistics Project Management",
        "Logistics Project",
        "Operations Project Management",
        "Project Management Supply Chain",
        "Project Coordinator Supply Chain",
        "Project Assistant Supply Chain",
        "Projektmanagement Logistik",
        "Projektmanagement Einkauf",
        "Projektkoordination Supply Chain",
        "PMO Supply Chain",
    ],

    # ADJACENT CATEGORY 2: CHANGE MANAGEMENT

    "change_management": [
        "Supply Chain Change Management",
        "Logistics Transformation",
        "Procurement Transformation",
        "Operations Transformation",
        "Change Management Supply Chain",
        "Supply Chain Digital Transformation",
        "Digitalisation Supply Chain",
        "Digitalisierung Logistik",
        "Digitalisierung Einkauf",
    ],

    # ADJACENT CATEGORY 3: BUSINESS OPERATIONS

    "business_operations": [
        "Business Operations Supply Chain",
        "Business Operations Logistics",
        "Operations Excellence",
        "Operational Excellence",
        "Operations Improvement",
        "Process Improvement Supply Chain",
        "Prozessoptimierung Logistik",
        "Prozessmanagement Supply Chain",
    ],

    # ADJACENT CATEGORY 4: CONTINUOUS IMPROVEMENT

    "operational_excellence": [
        "Lean Supply Chain",
        "Lean Logistics",
        "Lean Procurement",
        "Continuous Improvement Supply Chain",
        "Supply Chain Excellence",
        "Logistics Excellence",
        "Six Sigma Supply Chain",
        "KVP Logistik",
    ],
}

# ==========================================================
# STUDENT SEARCH QUERIES
# ==========================================================

STUDENT_SEARCH_QUERIES = [

    "Werkstudent Supply Chain",
    "Werkstudent Logistik",
    "Werkstudent Einkauf",
    "Werkstudent Beschaffung",
    "Werkstudent Materialplanung",
    "Werkstudent Produktionsplanung",
    "Werkstudent Disposition",
    "Werkstudent Procurement",
    "Werkstudent Logistics",
    "Werkstudent Supply Planning",
    "Werkstudent Bestandsmanagement",

    "Working Student Supply Chain",
    "Working Student Procurement",
    "Working Student Logistics",
    "Working Student Planning",
    "Working Student Inventory",

    "Praktikum Supply Chain",
    "Praktikum Logistik",
    "Praktikum Einkauf",
    "Praktikum Beschaffung",
    "Praktikum Operations",
    "Praktikum Materialplanung",
    "Praktikum Produktionsplanung",

    "Internship Supply Chain",
    "Internship Procurement",
    "Internship Logistics",
    "Internship Planning",
    "Internship Operations",

    "Pflichtpraktikum Supply Chain",
    "Pflichtpraktikum Logistik",
    "Pflichtpraktikum Einkauf",
    "Freiwilliges Praktikum Supply Chain",
]

# ==========================================================
# PORTALS
# ==========================================================

JOB_SOURCES = [
    "Bundesagentur für Arbeit",
    "StepStone",
    "Indeed",
    "LinkedIn",
    "XING",
    "JOIN",
    "Jobware",
    "meinestadt.de",
    "Jobvector",
    "Glassdoor",
    "Google Jobs",
    "Workday",
    "Personio",
    "SmartRecruiters",
    "Greenhouse",
    "Lever",
    "SAP SuccessFactors",
    "Recruitee",
    "Teamtailor",
    "Ashby",
    "Workable",
    "BambooHR",
    "softgarden",
    "Umantis",
    "onlyfy",
]

# ==========================================================
# TARGET COMPANIES
# ==========================================================

TARGET_COMPANIES = [

    # FMCG AND FOOD

    "Nestle", "Unilever", "Procter & Gamble",
    "Mondelez", "Ferrero", "Mars", "Danone",
    "Coca-Cola", "PepsiCo", "Kraft Heinz",
    "Dr. Oetker", "REWE", "EDEKA", "ALDI",
    "Lidl", "METRO", "HelloFresh", "Picnic",

    # LOGISTICS

    "DHL", "DB Schenker", "DSV", "Kuehne Nagel",
    "Rhenus", "Hellmann Worldwide Logistics",
    "DACHSER", "Amazon", "Fiege", "GXO Logistics",

    # MANUFACTURING AND AUTOMOTIVE

    "Bosch", "Siemens", "Schaeffler",
    "Continental", "ZF", "BASF", "Bayer",
    "Henkel", "Covestro", "thyssenkrupp",
    "Mercedes-Benz", "BMW", "Volkswagen", "Ford",

    # RETAIL AND E-COMMERCE

    "Zalando", "Flaconi", "Westwing",
    "Otto", "Fressnapf",

    # INDUSTRIAL AND ENGINEERING

    "Knorr-Bremse", "Festo", "Phoenix Contact",
    "WAGO", "Krones", "GEA", "KION Group",
    "VOSS Automotive",
]

# ==========================================================
# LOCATION AND DUPLICATE SETTINGS
# ==========================================================

GERMANY_WIDE_SEARCH = True
REMOVE_DUPLICATES = True

# ==========================================================
# NOTIFICATION SETTINGS
# ==========================================================

NOTIFICATION_PLATFORM = "NTFY"
NTFY_TOPIC_ENVIRONMENT_VARIABLE = "NTFY_TOPIC"

# ==========================================================
# SEARCH CONFIGURATION SUMMARY
# ==========================================================

if __name__ == "__main__":

    print("=" * 55)
    print("GERMANY SCM STUDENT JOB SCRAPER")
    print("=" * 55)

    print("Country:", COUNTRY)
    print("Location:", LOCATION)
    print("Languages:", LANGUAGES)
    print("Posted within:", POSTED_WITHIN_HOURS, "hours")

    print("Core categories:", 5)
    print("Adjacent categories:", 4)

    print(
        "Total keywords:",
        sum(len(v) for v in JOB_CATEGORIES.values())
    )

    print("Student search queries:", len(STUDENT_SEARCH_QUERIES))
    print("Job portals:", len(JOB_SOURCES))
    print("Target companies:", len(TARGET_COMPANIES))

    print("=" * 55)
