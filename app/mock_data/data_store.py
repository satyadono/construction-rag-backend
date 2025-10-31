"""
Centralized mock data store for Construction RAG Backend
Based on the specification in generate.md
"""


# Single project data following the specification
PROJECT = {
    "project_id": "202500368031",
    "name": "Metro Line 4 - Phase 2",
    "location": "Mumbai",
    "status": "In Progress",
    "summary": "Construction of metro corridor between Wadala and Kasarvadavali including 11 stations.",
    "documents": ["BOQ_Metro.pdf", "Contractor_Details.pdf", "Schedule.pdf"],
    "num_tables": 3,
    "num_entities": 7
}

# Tables data with rich construction information
TABLES = [
    {
        "table_id": "202500368031tbl_1",
        "project_id": "202500368031",
        "name": "BOQ Summary",
        "num_rows": 3,
        "columns": ["Item", "Quantity", "Unit", "Rate"],
        "rows": [
            {"Item": "Cement", "Quantity": "2000", "Unit": "Bags", "Rate": "₹320"},
            {"Item": "Steel", "Quantity": "15000", "Unit": "Kg", "Rate": "₹72"},
            {"Item": "Sand", "Quantity": "8000", "Unit": "Cu.m", "Rate": "₹110"}
        ]
    },
    {
        "table_id": "202500368031tbl_2",
        "project_id": "202500368031",
        "name": "Material Requirements - Station 5",
        "num_rows": 2,
        "columns": ["Material", "Quantity", "Unit"],
        "rows": [
            {"Material": "Cement", "Quantity": "500", "Unit": "Bags"},
            {"Material": "Steel Bars", "Quantity": "2500", "Unit": "Kg"}
        ]
    },
    {
        "table_id": "202500368031tbl_3",
        "project_id": "202500368031",
        "name": "Construction Schedule (Simplified)",
        "num_rows": 3,
        "columns": ["Task", "Start Date", "End Date", "Status"],
        "rows": [
            {"Task": "Foundation Work", "Start Date": "2025-01-01", "End Date": "2025-02-15", "Status": "Completed"},
            {"Task": "Structural Frame", "Start Date": "2025-02-20", "End Date": "2025-04-30", "Status": "In Progress"},
            {"Task": "Finishing", "Start Date": "2025-05-01", "End Date": "2025-06-15", "Status": "Pending"}
        ]
    }
]

# Entities data for the project
ENTITIES = {
    "project_id": "202500368031",
    "companies": ["ABC Infra Ltd", "XYZ Constructions"],
    "engineers": ["Rahul Mehta", "S. Nair"],
    "locations": ["Wadala", "Kasarvadavali"]
}

# Chat responses with proper references
CHAT_RESPONSES = {
    "materials station 5": {
        "answer": "Station 5 requires 500 bags of cement and 2500 kg of steel bars, as listed in the Material Requirements - Station 5 table.",
        "references": [
            {"table_id": "202500368031tbl_2", "source": "BOQ_Metro.pdf", "page": 12}
        ]
    },
    "main contractor": {
        "answer": "The main contractors are XYZ Constructions and ABC Infra Ltd as per the Contractor_Details.pdf file.",
        "references": [
            {"entity_type": "Company", "value": "XYZ Constructions"},
            {"entity_type": "Company", "value": "ABC Infra Ltd"},
            {"source": "Contractor_Details.pdf", "page": 2}
        ]
    },
    "construction schedule": {
        "answer": "The foundation work is completed, structural frame is in progress, and finishing is scheduled to start in May 2025 as per the Construction Schedule table.",
        "references": [
            {"table_id": "202500368031tbl_3", "source": "Schedule.pdf", "page": 4}
        ]
    },
    "cement availability": {
        "answer": "As per inventory records, 480 out of 500 cement bags are available on site.",
        "references": [
            {"source": "Material_Log_March.pdf", "page": 3}
        ]
    },
    "default": {
        "answer": "I can help you with information about the Metro Line 4 Phase 2 project. You can ask about materials, schedules, contractors, or any other project details.",
        "references": []
    }
}

# Chat history storage
CHAT_HISTORY = {
    "chat_001": [
        {
            "query": "What are the materials required for Station 5?",
            "answer": "Station 5 requires 500 bags of cement and 2500 kg of steel bars.",
            "references": [{"table_id": "202500368031tbl_2"}]
        },
        {
            "query": "Is cement available on site?",
            "answer": "As per inventory records, 480 out of 500 cement bags are available on site.",
            "references": [{"source": "Material_Log_March.pdf", "page": 3}]
        }
    ]
}

# Helper functions to get project-filtered data
def get_project_data(project_id: str):
    """Get project data if project_id matches"""
    if project_id == PROJECT["project_id"]:
        return PROJECT
    return None

def get_all_projects_data():
    """Get all available projects for discovery"""
    # In production, this would return all projects the user has access to
    # For now, we return the single project available
    return [PROJECT]

def get_project_tables(project_id: str):
    """Get tables for the specified project"""
    if project_id == PROJECT["project_id"]:
        return TABLES
    return []

def get_table_by_id(table_id: str, project_id: str):
    """Get specific table by ID if it belongs to the project"""
    if project_id == PROJECT["project_id"]:
        for table in TABLES:
            if table["table_id"] == table_id:
                return table
    return None

def get_project_entities(project_id: str):
    """Get entities for the specified project"""
    if project_id == PROJECT["project_id"]:
        # Return only the entity mappings, excluding project_id field
        return {
            "companies": ENTITIES["companies"],
            "engineers": ENTITIES["engineers"],
            "locations": ENTITIES["locations"]
        }
    return {}

def get_chat_response(query: str, project_id: str):
    """Get context-aware chat response for the project"""
    if project_id != PROJECT["project_id"]:
        return CHAT_RESPONSES["default"]
    
    # Simple keyword matching for demo
    query_lower = query.lower()
    
    if "station 5" in query_lower and "material" in query_lower:
        return CHAT_RESPONSES["materials station 5"]
    elif "contractor" in query_lower:
        return CHAT_RESPONSES["main contractor"]
    elif "schedule" in query_lower:
        return CHAT_RESPONSES["construction schedule"]
    elif "cement" in query_lower and "available" in query_lower:
        return CHAT_RESPONSES["cement availability"]
    else:
        return CHAT_RESPONSES["default"]

def get_chat_history(chat_id: str, project_id: str):
    """Get chat history for a specific chat_id and project"""
    if project_id == PROJECT["project_id"]:
        return CHAT_HISTORY.get(chat_id, [])
    return []

def store_chat_message(chat_id: str, query: str, answer: str, references: list, project_id: str):
    """Store a chat message in history"""
    if project_id == PROJECT["project_id"]:
        if chat_id not in CHAT_HISTORY:
            CHAT_HISTORY[chat_id] = []
        
        CHAT_HISTORY[chat_id].append({
            "query": query,
            "answer": answer,
            "references": references
        })
