import re
from typing import Dict, Optional, Tuple

class LogParser:
    @staticmethod
    def extract_error(log_text: str) -> Dict:
        lines = log_text.splitlines()

        # 1. חיפוש שורת Traceback
        tb_index = None
        for i, line in enumerate(lines):
            if "Traceback (most recent call last)" in line or "Traceback" in line:
                tb_index = i
                break

        if tb_index is None:
            # לא מצאנו בכלל Traceback – תחזיר unknown
            return {
                "error_type": "unknown",
                "message": "לא נמצא Traceback תקין",
                "last_frame": None,
                "full_traceback": log_text,
            }

        # 2. חיפוש שורת השגיאה (בד"כ השורה האחרונה אחרי ה‑Traceback)
        error_type = "UnknownError"
        message = ""
        last_frame = None

        # חפש שורות "File ..." כדי לתפוס את הפריים האחרון
        for line in lines[tb_index:]:
            if 'File "' in line or "File \"" in line:
                last_frame = line.strip()

        # חפש מהסוף שורה שנראית כמו XXXError: ...
        for line in reversed(lines[tb_index:]):
            stripped = line.strip()
            m = re.match(r"([A-Za-z_]+Error|Exception|RuntimeError)\s*:?(.+)?", stripped)
            if m:
                error_type = m.group(1)
                msg = (m.group(2) or "").strip()
                message = msg if msg else stripped
                break

        if not message:
            message = "לא זוהתה הודעת שגיאה ברורה"

        return {
            "error_type": error_type,
            "message": message,
            "last_frame": last_frame,
            "full_traceback": "\n".join(lines[tb_index:]),
        }
