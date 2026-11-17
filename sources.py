
# ==========================================================
# GERMANY SCM, PROCUREMENT & LOGISTICS STUDENT JOB SCRAPER
# ==========================================================

# COUNTRY SETTINGS

COUNTRY = "Germany"
COUNTRY_CODE = "DE"
LOCATION = "All Germany"

# JOB FRESHNESS

POSTED_WITHIN_HOURS = 24

# LANGUAGES

LANGUAGES = [
    "English",
    "German"
]

# EMPLOYMENT TYPES
# Only student and internship opportunities

EMPLOYMENT_TYPES = [
    "Internship",
    "Intern",
    "Internship Student",
    "Working Student",
    "Werkstudent",
    "Werkstudentin",
    "Praktikum",
    "Pflichtpraktikum",
    "Freiwilliges Praktikum",
    "Praxissemester",
    "Student Internship",
    "Internship in Supply Chain",
    "Internship in Procurement",
    "Internship in Logistics",
    "Internship in Operations",
    "Student Assistant",
    "Student Trainee"
]

# ==========================================================
# JOB CATEGORIES AND SEARCH KEYWORDS
# ==========================================================

JOB_CATEGORIES = {

    "Procurement": [
        "Procurement",
        "Purchasing",
        "Strategic Procurement",
        "Operational Procurement",
        "Strategic Sourcing",
        "Global Sourcing",
        "Category Management",
        "Junior Buyer",
        "Purchasing Assistant",
        "Procurement Assistant",
        "Buyer",
        "Assistant Buyer",
        "Einkauf",
        "Beschaffung",
        "Operativer Einkauf",
        "Strategischer Einkauf",
        "Einkaufsassistenz",
        "Einkaufspraktikum",
        "Einkaufsmanagement"
    ],

    "Supply Chain Management": [
        "Supply Chain",
        "Supply Chain Management",
        "Supply Chain Analyst",
        "Supply Chain Coordinator",
        "Supply Chain Specialist",
        "Supply Chain Intern",
        "Supply Chain Working Student",
        "Lieferkettenmanagement",
        "Supply Chain Planning",
        "End-to-End Supply Chain",
        "Supply Chain Operations"
    ],

    "Logistics": [
        "Logistics",
        "Logistics Coordinator",
        "Logistics Analyst",
        "Logistics Planning",
        "Transport Management",
        "Freight Management",
        "Warehouse Management",
        "Distribution",
        "Shipping",
        "Spedition",
        "Logistik",
        "Transportlogistik",
        "Lagerlogistik",
        "Distributionslogistik",
        "Versand",
        "Logistikplanung"
    ],

    "Material Management": [
        "Material Management",
        "Material Planning",
        "Material Planner",
        "Material Controller",
        "Material Requirements Planning",
        "MRP",
        "Materialwirtschaft",
        "Materialdisposition",
        "Disposition",
        "Produktionsmaterialplanung",
        "Bestandsmanagement",
        "Materialsteuerung"
    ],

    "Inventory Management": [
        "Inventory Management",
        "Inventory Control",
        "Stock Management",
        "Stock Controller",
        "Warehouse Inventory",
        "Lagerbestand",
        "Bestandsplanung",
        "Bestandskontrolle",
        "Inventur"
    ],

    "Demand Planning": [
        "Demand Planning",
        "Demand Planner",
        "Forecasting",
        "Supply Planning",
        "Production Planning",
        "S&OP",
        "Sales and Operations Planning",
        "Bedarfsplanung",
        "Absatzplanung",
        "Produktionsplanung",
        "Produktionssteuerung"
    ],

    "Operations": [
        "Operations Management",
        "Operations Coordinator",
        "Operations Analyst",
        "Operations Specialist",
        "Business Operations",
        "Operations Planning",
        "Order Management",
        "Fulfilment",
        "Prozessmanagement",
        "Betriebsorganisation",
        "Operatives Management"
    ],

    "Production": [
        "Production Planning",
        "Production Control",
        "Production Coordination",
        "Manufacturing Planning",
        "Production Management",
        "Produktionsplanung",
        "Produktionssteuerung",
        "Fertigungsplanung",
        "Fertigungssteuerung",
        "Produktionslogistik"
    ],

    "Supplier Management": [
        "Supplier Management",
        "Supplier Development",
        "Supplier Performance",
        "Supplier Quality",
        "Vendor Management",
        "Strategic Sourcing",
        "Category Management",
        "Lieferantenmanagement",
        "Lieferantenentwicklung",
        "Lieferantenqualität"
    ],

    "Project Management": [
        "Project Management",
        "Project Coordinator",
        "Project Assistant",
        "Project Analyst",
        "Supply Chain Project",
        "Procurement Project",
        "Logistics Project",
        "PMO",
        "Projektmanagement",
        "Projektkoordination",
        "Projektassistenz",
        "Projektplanung"
    ],

    "Product Management": [
        "Product Management",
        "Product Manager",
        "Junior Product Manager",
        "Product Operations",
        "Product Coordinator",
        "Product Analyst",
        "Product Development",
        "Produktmanagement",
        "Produktentwicklung",
        "Produktkoordination"
    ],

    "Lean Management": [
        "Lean Management",
        "Lean Manufacturing",
        "Lean Operations",
        "Continuous Improvement",
        "Process Improvement",
        "Operational Excellence",
        "Six Sigma",
        "Kaizen",
        "Prozessoptimierung",
        "Lean Produktion",
        "KVP",
        "Operational Excellence"
    ],

    "Quality Management": [
        "Quality Management",
        "Quality Assurance",
        "Quality Control",
        "Supplier Quality",
        "Quality Engineer",
        "Quality Analyst",
        "Qualitätsmanagement",
        "Qualitätssicherung",
        "Qualitätskontrolle"
    ],

    "International Trade": [
        "Import",
        "Export",
        "International Logistics",
        "Customs",
        "Customs Operations",
        "Global Trade",
        "Trade Compliance",
        "Zoll",
        "Exportmanagement",
        "Importmanagement",
        "Außenhandel"
    ],

    "FMCG and Food Supply Chain": [
        "FMCG",
        "Food Supply Chain",
        "Food Logistics",
        "Retail Supply Chain",
        "Cold Chain",
        "Packaging",
        "Demand Planning FMCG",
        "Food Procurement",
        "Lebensmittellogistik",
        "Kühlkettenlogistik",
        "Verpackungsmanagement"
    ],

    "Supply Chain Data and Analytics": [
        "Supply Chain Analyst",
        "Procurement Analyst",
        "Logistics Analyst",
        "Operations Analyst",
        "Supply Chain Data Analyst",
        "Inventory Analyst",
        "Planning Analyst",
        "Business Analyst Supply Chain",
        "Power BI Supply Chain",
        "Datenanalyse Logistik"
    ],

    "Sustainability": [
        "Sustainable Supply Chain",
        "Sustainable Procurement",
        "Green Logistics",
        "ESG Supply Chain",
        "Circular Supply Chain",
        "Sustainability Operations",
        "Nachhaltige Beschaffung",
        "Nachhaltige Logistik"
    ]
}

# ==========================================================
# JOB PORTALS AND ATS PLATFORMS TO TARGET
# ==========================================================

JOB_SOURCES = [

    # German job portals
    "Bundesagentur für Arbeit",
    "StepStone",
    "Indeed",
    "LinkedIn",
    "XING",
    "JOIN",
    "Jobware",
    "meinestadt.de",
    "Jobbörse",
    "Jobvector",

    # International job portals
    "Glassdoor",
    "Google Jobs",

    # Applicant tracking systems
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
    "onlyfy"
]

# ==========================================================
# COMPANY CAREER PAGES TO TARGET
# ==========================================================

TARGET_COMPANIES = [

    # FMCG and food
    "Nestle",
    "Unilever",
    "Procter & Gamble",
    "Mondelez",
    "Ferrero",
    "Mars",
    "Danone",
    "Coca-Cola",
    "PepsiCo",
    "Kraft Heinz",
    "Dr. Oetker",
    "REWE",
    "EDEKA",
    "ALDI",
    "Lidl",
    "METRO",

    # Logistics and transportation
    "DHL",
    "DB Schenker",
    "DSV",
    "Kuehne Nagel",
    "Rhenus",
    "Hellmann Worldwide Logistics",
    "DACHSER",
    "Amazon",
    "Fiege",
    "GXO Logistics",

    # Manufacturing and automotive
    "Bosch",
    "Siemens",
    "Schaeffler",
    "Continental",
    "ZF",
    "BASF",
    "Bayer",
    "Henkel",
    "Covestro",
    "thyssenkrupp",
    "Mercedes-Benz",
    "BMW",
    "Volkswagen",
    "Ford",

    # Retail and e-commerce
    "Zalando",
    "Flaconi",
    "Westwing",
    "Otto",
    "Picnic",
    "HelloFresh",
    "Fressnapf",

    # Industrial and engineering
    "Knorr-Bremse",
    "Festo",
    "Phoenix Contact",
    "WAGO",
    "Krones",
    "GEA",
    "KION Group",
    "VOSS Automotive"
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
    print("GERMANY SCM & LOGISTICS STUDENT JOB SCRAPER")
    print("=" * 55)

    print("Country:", COUNTRY)
    print("Location:", LOCATION)
    print("Languages:", ", ".join(LANGUAGES))
    print("Employment types:", ", ".join(EMPLOYMENT_TYPES))
    print("Posted within:", POSTED_WITHIN_HOURS, "hours")

    print("Job categories:", len(JOB_CATEGORIES))
    print(
        "Search keywords:",
        sum(len(keywords) for keywords in JOB_CATEGORIES.values())
    )

    print("Target job platforms:", len(JOB_SOURCES))
    print("Target companies:", len(TARGET_COMPANIES))

    print("Duplicate removal:", REMOVE_DUPLICATES)
    print("Notification platform:", NOTIFICATION_PLATFORM)

    print("=" * 55)
