import re
from extractors.base_extractor import BaseExtractor
from schemas.schemas import SCHEMAS

class SeminarExtractor(BaseExtractor):
    def extract_details(self, text: str, common: dict) -> dict:
        details = dict(SCHEMAS["seminar_meeting"])

        details["title"] = self._find_title(text)
        details["speaker"] = self._find_speaker(text)
        details["venue"] = common.get("location") or self._find_venue(text)
        details["registration_link"] = self._find_link(text)

        return details

    def _find_title(self, text: str):
        m = re.search(r"(Seminar|Workshop|Meeting)\s*(on|about)?\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        if m:
            return m.group(0).strip()
        # fallback: first line
        return text.split("\n")[0].strip() if text.strip() else None

    def _find_speaker(self, text: str):
        m = re.search(r"(Speaker|Guest|Resource person)\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        return m.group(2).strip() if m else None

    def _find_venue(self, text: str):
        m = re.search(r"(Venue|Place|Location)\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        return m.group(2).strip() if m else None

    def _find_link(self, text: str):
        m = re.search(r"(https?://\S+)", text)
        return m.group(1).strip() if m else None
