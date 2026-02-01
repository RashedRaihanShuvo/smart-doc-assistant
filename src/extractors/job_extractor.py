import re
from extractors.base_extractor import BaseExtractor
from schemas.schemas import SCHEMAS

class JobExtractor(BaseExtractor):
    def extract_details(self, text: str, common: dict) -> dict:
        details = dict(SCHEMAS["job_circular"])

        details["company"] = self._find_company(text)
        details["position"] = self._find_positions(text)
        details["experience"] = self._find_experience(text)
        details["deadline"] = self._find_deadline(text)
        details["location"] = common.get("location") or self._find_location(text)
        details["requirements"] = self._find_requirements(text)
        details["salary_range"] = self._find_salary(text)

        return details

    def _find_company(self, text: str):
        # Example: "Kite Games Studio is hiring"
        m = re.search(r"([A-Z][A-Za-z0-9 &.,]+?)\s+(is hiring|is looking for|hiring)", text, re.IGNORECASE)
        return m.group(1).strip() if m else None

    def _find_positions(self, text: str):
        positions = []
        patterns = [
            r"Position\s*:\s*(.+)",
            r"We’re looking for\s+(.+)",
            r"Hiring\s+(.+)"
        ]
        for p in patterns:
            m = re.search(p, text, re.IGNORECASE)
            if m:
                raw = m.group(1)
                parts = re.split(r",|/| and ", raw)
                for part in parts:
                    pos = part.strip(" .-")
                    if pos and pos not in positions:
                        positions.append(pos)
        return positions

    def _find_experience(self, text: str):
        # Example: "0–2 years", "2 to 3 years", "Freshers are welcome"
        if re.search(r"freshers?\s+are\s+welcome", text, re.IGNORECASE):
            return "Freshers welcome"
        m = re.search(r"\b\d+\s*(?:–|-|to)\s*\d+\s*years?\b", text, re.IGNORECASE)
        if m:
            return m.group(0)
        return None

    def _find_deadline(self, text: str):
        # Look for "Deadline:" line
        m = re.search(r"(Deadline|Apply by|Last date)\s*:\s*(.+)", text, re.IGNORECASE)
        if m:
            return m.group(2).strip()
        # fallback: first detected date
        dates = re.findall(r"\b\d{1,2}\s+\w+\s+\d{4}\b", text)
        return dates[0] if dates else None

    def _find_location(self, text: str):
        m = re.search(r"Location\s*:\s*(.+)", text, re.IGNORECASE)
        return m.group(1).strip() if m else None

    def _find_requirements(self, text: str):
        reqs = []
        keywords = ["requirements", "skills", "must have", "qualification", "proficiency"]
        lines = text.split("\n")
        capture = False

        for line in lines:
            low = line.lower()
            if any(k in low for k in keywords):
                capture = True
                continue
            if capture:
                clean = line.strip("•- \t")
                if not clean:
                    break
                reqs.append(clean)

        return reqs[:10]

    def _find_salary(self, text: str):
        # Example: 40,000 – 60,000 BDT
        m = re.search(r"\b\d{2,3},?\d{3}\s*(?:–|-|to)\s*\d{2,3},?\d{3}\s*(BDT|Tk)?\b", text)
        return m.group(0) if m else None
