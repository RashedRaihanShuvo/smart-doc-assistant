import re
from utils.sentence_splitter import split_sentences

class CommonExtractor:
    def extract(self, text: str) -> dict:
        sentences = split_sentences(text)

        dates = self._extract_dates(text)
        times = self._extract_times(text)
        location = self._extract_location(text)

        key_lines = self._key_lines(sentences)
        summary = " ".join(key_lines[:2]) if key_lines else (sentences[0] if sentences else "")

        return {
            "dates": dates,
            "times": times,
            "location": location,
            "key_lines": key_lines[:5],
            "summary": summary
        }

    def _extract_dates(self, text: str) -> list[str]:
        patterns = [
            r"\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b",
            r"\b\d{1,2}\s+(?:Jan|January|Feb|February|Mar|March|Apr|April|May|Jun|June|Jul|July|Aug|August|Sep|September|Oct|October|Nov|November|Dec|December)\s+\d{4}\b",
        ]
        found = []
        for p in patterns:
            found += re.findall(p, text, flags=re.IGNORECASE)
        # remove duplicates, keep order
        seen = set()
        out = []
        for x in found:
            x = x.strip()
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out

    def _extract_times(self, text: str) -> list[str]:
        patterns = [
            r"\b\d{1,2}:\d{2}\s?(?:AM|PM|am|pm)?\b",
            r"\b\d{1,2}\s?(?:AM|PM|am|pm)\b",
        ]
        found = []
        for p in patterns:
            found += re.findall(p, text)
        # Deduplicate
        seen = set()
        out = []
        for x in found:
            x = x.strip()
            if x and x not in seen:
                seen.add(x)
                out.append(x)
        return out

    def _extract_location(self, text: str) -> str | None:
        keywords = ["Room", "Lab", "Auditorium", "Hall", "Building", "Campus", "রুম", "ল্যাব", "মিলনায়তন", "ভবন", "ক্যাম্পাস"]
        low = text.lower()
        for kw in keywords:
            idx = low.find(kw.lower())
            if idx != -1:
                window = text[idx: idx + 120]
                # stop at newline
                return window.split("\n")[0].strip()
        return None

    def _key_lines(self, sentences: list[str]) -> list[str]:
        keywords = ["deadline", "শেষ তারিখ", "exam", "পরীক্ষা", "venue", "স্থান", "room", "রুম", "apply", "আবেদন", "mandatory", "অবশ্যই"]
        scored = []
        for s in sentences:
            score = 0
            ls = s.lower()
            for kw in keywords:
                if kw.lower() in ls:
                    score += 2
            score += max(0, 40 - len(s)) * 0.02
            scored.append((score, s))
        scored.sort(reverse=True, key=lambda x: x[0])
        return [s for _, s in scored if s.strip()]
