import re
from extractors.base_extractor import BaseExtractor
from schemas.schemas import SCHEMAS

class ScholarshipExtractor(BaseExtractor):
    def extract_details(self, text: str, common: dict) -> dict:
        details = dict(SCHEMAS["scholarship_admission"])

        details["deadline"] = self._find_deadline(text, common)
        details["eligibility"] = self._find_eligibility(text)
        details["required_docs"] = self._find_required_docs(text)
        details["apply_link"] = self._find_link(text)

        return details

    def _find_deadline(self, text: str, common: dict):
        m = re.search(r"(deadline|last date|শেষ তারিখ)\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        if m:
            return m.group(2).strip()
        dates = common.get("dates", [])
        return dates[0] if dates else None

    def _find_eligibility(self, text: str):
        lines = []
        for line in text.split("\n"):
            low = line.lower()
            if any(k in low for k in ["eligibility", "eligible", "cgpa", "gpa", "requirements", "যোগ্যতা"]):
                clean = line.strip("•- \t")
                if clean:
                    lines.append(clean)
        return lines[:10]

    def _find_required_docs(self, text: str):
        docs = []
        m = re.search(r"(documents|required documents|required docs|প্রয়োজনীয় কাগজপত্র)\s*[:\-]?\s*(.+)", text, re.IGNORECASE)
        if m:
            raw = m.group(2)
            parts = [p.strip(" •-") for p in re.split(r"[,\n;]+", raw) if p.strip()]
            docs.extend(parts)
        return docs[:15]

    def _find_link(self, text: str):
        m = re.search(r"(https?://\S+)", text)
        return m.group(1).strip() if m else None
