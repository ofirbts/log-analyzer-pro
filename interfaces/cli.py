from core.parser import LogParser
from core.recipes import RECIPES
from rich.console import Console
from rich.panel import Panel
from typing import Dict

console = Console()

def analyze_log_cli(log_text: str):
    """ממשק CLI עם צבעים יפים"""
    parsed = LogParser.extract_error(log_text)
    
    console.print(Panel(f"[bold red]❌ {parsed['error_type']}: {parsed['message']}[/]", 
                       title="שגיאה מזוהה"))
    
    # חפש מתכון מוכן
    recipe = find_recipe(parsed)
    if recipe:
        show_recipe(recipe, parsed)
    else:
        console.print("[yellow]שגיאה לא מוכרת - ממתין ל-LLM...[/]")
        # TODO: קריאה ל-brain

def find_recipe(parsed: Dict):
    """מחפש מתכון לשגיאה"""
    error_type = parsed['error_type']
    if error_type in RECIPES:
        return RECIPES[error_type]
    return None

def show_recipe(recipe: Dict, parsed: Dict):
    console.print("\n[bold green]📋 צעדי בדיקה:[/]")
    for step in recipe['check_locations']:
        console.print(f"  • {step}")
    
    console.print("\n[bold blue]🔧 אופציות פתרון:[/]")
    for option in recipe['solution_options']:
        console.print(f"  • {option}")
    
    console.print(f"\n[bold magenta]🎯 המלצה:[/] {recipe['recommendation']}")
