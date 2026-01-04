from openai import OpenAI
from models.schema import AnalysisResult
from core.recipes import RECIPES
from typing import Dict

class ErrorBrain:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
    
    def analyze_with_llm(self, parsed_error: Dict) -> AnalysisResult:
        """משתמש ב-LLM להסבר חכם"""
        prompt = f"""
נתח את שגיאת הפייתון הבאה:

ERROR TYPE: {parsed_error['error_type']}
MESSAGE: {parsed_error['message']}
LAST FRAME: {parsed_error['last_frame']}

תן הסבר בעברית בפורמט מדויק:
SUMMARY: תיאור קצר של הבעיה
CHECK: 3 מקומות ספציפיים לבדוק
OPTIONS: 3 אופציות לפתרון  
RECOMMENDATION: מה לעשות קודם

היה ספציפי לקובצים/פקודות/שורות מדויקות.
"""
        
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )
        
        # פשטות - מחזיר את התשובה כטקסט (אפשר לפרק ל-JSON בהמשך)
        return AnalysisResult(
            summary="LLM Analysis (ראה פלט מלא בהודעה)",
            check_locations=["ראה פלט LLM"],
            solution_options=["ראה פלט LLM"],
            recommendation=response.choices[0].message.content,
            error_type=parsed_error['error_type']
        )
