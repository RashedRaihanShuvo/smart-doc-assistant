import re
from extractors.base_extractor import BaseExtractor
from schemas.schemas import SCHEMAS

class RoutineExtractor(BaseExtractor):
    def extract_details(self, text: str, common: dict) -> dict:
        details = dict(SCHEMAS["routine"])
        details["effective_from"] = self._find_effective_from(text, common)
        details["entries"] = self._parse_entries(text)
        return details

    def _find_effective_from(self, text: str, common: dict):
        m = re.search(r"(effective from|starts from|from)\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        if m:
            return m.group(2).strip()
        # fallback: first extracted date from common
        dates = common.get("dates", [])
        return dates[0] if dates else None

    def _parse_entries(self, text: str):
        """
        Very simple MVP parser:
        Looks for lines like:
        Sunday 8:00-9:30 CSE-2201 Room 205
        """
        entries = []
        for line in text.split("\n"):
            line = line.strip()
            if not line:
                continue

            m = re.search(
                r"\b(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)\b\s+(.+)",
                line, re.IGNORECASE
            )
            if not m:
                continue

            day = m.group(1).capitalize()
            rest = m.group(2).strip()

            # time range like 8:00-9:30 or 08:00-09:30
            time_m = re.search(r"\b\d{1,2}:\d{2}\s*[-–]\s*\d{1,2}:\d{2}\b", rest)
            time = time_m.group(0) if time_m else None

            code_m = re.search(r"\b[A-Z]{2,4}\s?[-]?\s?\d{3,4}\b", rest)
            course = code_m.group(0).replace(" ", "") if code_m else None

            room_m = re.search(r"\b(Room|রুম)\s*\d+\b", rest, re.IGNORECASE)
            room = room_m.group(0) if room_m else None

            entries.append({
                "day": day,
                "time": time,
                "course_code": course,
                "room": room,
                "raw": line
            })

        return entries[:30]
