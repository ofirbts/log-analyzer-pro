from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from core.parser import LogParser
from core.recipes import RECIPES

app = FastAPI(title="מסביר שגיאות פייתון Pro", version="2.0")

HTML_PRO = """
<!DOCTYPE html>
<html dir="rtl" lang="he">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>מסביר שגיאות פייתון Pro</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { 
            max-width: 1200px; 
            margin: 0 auto;
            display: flex; 
            gap: 30px;
            height: calc(100vh - 40px);
        }
        .sidebar {
            background: rgba(255,255,255,0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 30px;
            width: 350px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            border: 1px solid rgba(255,255,255,0.2);
        }
        .main-content {
            flex: 1;
            background: rgba(255,255,255,0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            border: 1px solid rgba(255,255,255,0.2);
            overflow-y: auto;
        }
        .logo { 
            font-size: 28px; 
            font-weight: 800; 
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 30px;
            text-align: center;
        }
        textarea { 
            width: 100%; 
            height: 200px; 
            padding: 20px; 
            border: 2px solid #e2e8f0; 
            border-radius: 15px; 
            font-family: 'Fira Code', monospace; 
            font-size: 14px;
            resize: vertical;
            transition: all 0.3s ease;
            background: #f8fafc;
            margin-bottom: 20px;
        }
        textarea:focus { border-color: #667eea; box-shadow: 0 0 0 3px rgba(102,126,234,0.1); }
        .analyze-btn { 
            width: 100%; 
            height: 55px; 
            background: linear-gradient(135deg, #10b981, #059669);
            color: white; 
            border: none; 
            border-radius: 15px; 
            font-size: 18px; 
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        .analyze-btn:hover { transform: translateY(-2px); box-shadow: 0 15px 30px rgba(16,185,129,0.4); }
        .result-card { margin-top: 25px; animation: slideIn 0.5s ease-out; }
        @keyframes slideIn { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
        .error-header {
            background: linear-gradient(135deg, #ef4444, #dc2626);
            color: white; padding: 25px; border-radius: 20px;
            font-size: 22px; font-weight: 700; margin-bottom: 20px;
        }
        .summary-section {
            background: linear-gradient(135deg, #fef3c7, #fde68a);
            padding: 25px; border-radius: 20px; margin-bottom: 20px;
            border-left: 5px solid #f59e0b; font-size: 16px;
        }
        .check-section {
            background: linear-gradient(135deg, #eff6ff, #dbeafe);
            padding: 25px; border-radius: 20px; margin-bottom: 20px;
            border-left: 5px solid #3b82f6;
        }
        .solutions-section {
            background: linear-gradient(135deg, #fffbeb, #fef3c7);
            padding: 25px; border-radius: 20px; margin-bottom: 20px;
            border-left: 5px solid #f59e0b;
        }
        .recommendation {
            background: linear-gradient(135deg, #10b981, #059669);
            color: white; padding: 30px; border-radius: 20px;
            text-align: center; font-size: 18px; font-weight: 600;
            box-shadow: 0 15px 30px rgba(16,185,129,0.3);
        }
        .step-item, .solution-item {
            padding: 15px; margin: 10px 0; background: white;
            border-radius: 12px; border-right: 4px solid;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        }
        .step-item { border-right-color: #3b82f6; }
        .solution-item { border-right-color: #f59e0b; }
        .footer {
            text-align: center; margin-top: 30px; padding-top: 20px;
            border-top: 1px solid #e2e8f0; color: #64748b; font-size: 14px;
        }
        @media (max-width: 768px) { .container { flex-direction: column; height: auto; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="sidebar">
            <div class="logo">🚀 Log Analyzer Pro</div>
            <form action="/analyze" method="post">
                <textarea name="log_text" placeholder="הדבק כאן Traceback או לוג שגיאה...&#10;&#10;דוגמה:&#10;Traceback (most recent call last):&#10;  File &quot;/app/main.py&quot;, line 10&#10;ImportError: cannot import name..." required></textarea>
                <button type="submit" class="analyze-btn">🔍 נתח שגיאה</button>
            </form>
        </div>
        <div class="main-content">
            <div id="result" style="display:none;" class="result-card"></div>
            <div class="footer">By Ofir Betesh © 2026</div>
        </div>
    </div>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML_PRO

@app.post("/analyze")
async def analyze_log(log_text: str = Form(...)):
    parsed = LogParser.extract_error(log_text)
    
    # חפש מתכון
    recipe = None
    msg_lower = parsed["message"].lower()
    
    for error_type, data in RECIPES.items():
        if parsed["error_type"] == error_type or any(pattern in msg_lower for pattern in data["patterns"]):
            recipe = data
            break
    
    # סיכום חכם (לא חוזר על ההודעה המקורית)
    smart_summary = {
        "ImportError": "פייתון לא מצליח לייבא פונקציה/מודול שנדרש",
        "ModuleNotFoundError": "חסר חבילה בסביבת ה-venv שלך",
        "AuthenticationError": "מפתח API שגוי או לא תקף",
        "RuntimeError": "שגיאת ריצה - בדוק הגדרות/תלויות"
    }.get(parsed["error_type"], "שגיאה בזמן טעינת/הרצת קוד")
    
    result_html = f"""
    <div class="result-card">
        <div class="error-header">
            ❌ {parsed['error_type']}: {parsed['message']}
            {'<br><small>📍 ' + parsed.get("last_frame", "לא זוהה") + '</small>' if parsed.get("last_frame") else ''}
        </div>
        <div class="summary-section">
            <strong>📝 מה קורה:</strong> {smart_summary}
        </div>
    """
    
    if recipe:
        result_html += f"""
        <div class="check-section">
            <h3 style="margin-bottom: 20px; color: #1e40af; font-size: 20px;">📋 איפה לבדוק:</h3>
            {''.join([f'<div class="step-item">• {loc}</div>' for loc in recipe['check_locations']])}
        </div>
        <div class="solutions-section">
            <h3 style="margin-bottom: 20px; color: #b45309; font-size: 20px;">🔧 איך לפתור:</h3>
            {''.join([f'<div class="solution-item">• {opt}</div>' for opt in recipe['solution_options']])}
        </div>
        <div class="recommendation">
            🎯 <strong>תתחיל כאן:</strong> {recipe['recommendation']}
        </div>
        """
    else:
        result_html += """
        <div class="recommendation">
            🧠 שגיאה חדשה - ניתוח LLM זמין בקרוב!
        </div>
        """
    
    result_html += "</div>"
    
    full_page = HTML_PRO.replace(
        '<div id="result" style="display:none;" class="result-card"></div>', 
        result_html
    )
    
    return HTMLResponse(content=full_page)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
