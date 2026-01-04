from typing import Dict, List

RECIPES = {
    "ImportError": {
        "patterns": ["cannot import name", "No module named"],
        "check_locations": [
            "בדוק שהפונקציה/מודול קיים בקובץ שמייבאים ממנו",
            "חפש circular imports בין המודולים",
            "ודא שהשם ב-exact match (case sensitive)"
        ],
        "solution_options": [
            "צור את הפונקציה/מודול החסר",
            "תקן את שם ה-import",
            "פרק circular import (העבר לקובץ משותף)"
        ],
        "recommendation": "בדוק ראשית אם הפונקציה קיימת, ואז חפש circular imports"
    },
    "ModuleNotFoundError": {
        "patterns": ["No module named"],
        "check_locations": [
            "pip list | grep <module_name>",
            "בדוק שה-venv מופעל",
            "requirements.txt מעודכן?"
        ],
        "solution_options": [
            "pip install <module_name>",
            "source venv/bin/activate",
            "pip freeze > requirements.txt"
        ],
        "recommendation": "pip install <module_name> && pip freeze > requirements.txt"
    },
    "AuthenticationError": {
        "patterns": ["401", "Incorrect API key", "Authentication"],
        "check_locations": [
            ".env file - בדוק OPENAI_API_KEY",
            "קובץ config.py - איך טוענים את ה-env",
            "OpenAI dashboard → API Keys"
        ],
        "solution_options": [
            "צור API key חדש ב-OpenAI dashboard",
            "הדבק ב-.env בלי רווחים/שורות חדשות",
            "uvicorn app.main:app --reload"
        ],
        "recommendation": "צור API key חדש והדבק ישירות ב-.env"
    }
}
