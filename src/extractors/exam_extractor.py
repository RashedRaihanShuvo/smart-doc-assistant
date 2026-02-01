import re
from extractors.base_extractor import BaseExtractor
from schemas.schemas import SCHEMAS

class ExamExtractor(BaseExtractor):
    def extract_details(self, text: str, common: dict) -> dict:
        details = dict(SCHEMAS["exam_notice"])  # copy schema defaults

        details["course_code"] = self._find_course_code(text)
        details["course_title"] = self._find_course_title(text)
        details["exam_type"] = self._find_exam_type(text)
        details["batch"] = self._find_batch(text)

        # venue: prefer common location if found
        details["venue"] = common.get("location") or self._find_venue(text)

        details["topics"] = self._find_topics(text)
        details["instructions"] = self._find_instructions(text)

        return details

    def _find_course_code(self, text: str):
        # Examples: CSE-2201, CSE 2201, MAT-1103
        m = re.search(r"\b[A-Z]{2,4}\s?[-]?\s?\d{3,4}\b", text)
        return m.group(0).replace(" ", "") if m else None

    def _find_course_title(self, text: str):
        # Look for "Course:" line
        m = re.search(r"(Course|Subject)\s*:\s*(.+)", text, flags=re.IGNORECASE)
        if not m:
            return None
        title = m.group(2).strip()
        # If the line contains code + title, remove code part
        title = re.sub(r"\b[A-Z]{2,4}\s?[-]?\s?\d{3,4}\b", "", title).strip(" -–:")
        return title if title else None

    def _find_exam_type(self, text: str):
        t = text.lower()
        if "mid" in t and "term" in t:
            return "midterm"
        if "final" in t:
            return "final"
        if "quiz" in t:
            return "quiz"
        if "viva" in t or "oral" in t:
            return "viva"
        if "class test" in t or "ct" in t:
            return "class_test"
        return None

    def _find_batch(self, text: str):
        # Example: Batch 20, 20th batch
        m = re.search(r"\bBatch\s*(\d{1,3})\b", text, flags=re.IGNORECASE)
        if m:
            return m.group(1)
        m2 = re.search(r"\b(\d{1,3})(st|nd|rd|th)\s+batch\b", text, flags=re.IGNORECASE)
        return m2.group(1) if m2 else None

    def _find_venue(self, text: str):
        # Find line containing Venue:
        m = re.search(r"Venue\s*:\s*(.+)", text, flags=re.IGNORECASE)
        return m.group(1).strip() if m else None

    def _find_topics(self, text: str):
        # Try: "Topics:" / "Syllabus:" line split by comma
        m = re.search(r"(Topics|Syllabus)\s*:\s*(.+)", text, flags=re.IGNORECASE)
        if not m:
            return []
        raw = m.group(2)
        parts = [p.strip(" -•\t") for p in re.split(r"[,\n;]+", raw) if p.strip()]
        return parts[:10]

    def _find_instructions(self, text: str):
        # Capture common instruction keywords from sentences
        instructions = []
        keywords = [
            "bring", "must", "mandatory", "no calculator", "calculator",
            "id card", "admit", "mobile", "phone", "prohibited",
            "অবশ্যই", "নিষেধ", "আইডি", "এডমিট", "ক্যালকুলেটর", "মোবাইল"
        ]
        for line in text.split("\n"):
            low = line.lower()
            if any(k in low for k in [kw.lower() for kw in keywords]):
                clean = line.strip()
                if clean and clean not in instructions:
                    instructions.append(clean)
        return instructions[:8]
