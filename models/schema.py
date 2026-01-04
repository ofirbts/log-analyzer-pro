from pydantic import BaseModel
from typing import List, Optional

class AnalysisResult(BaseModel):
    summary: str
    check_locations: List[str]
    solution_options: List[str]
    recommendation: str
    error_type: str
    file_line: Optional[str] = None
