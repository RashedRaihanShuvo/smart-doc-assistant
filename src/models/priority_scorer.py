class PriorityScorer:
    def score(self, text: str, dates: list[str]) -> str:
        t = text.lower()
        urgent_keywords = ["urgent", "asap", "mandatory", "deadline", "শেষ তারিখ", "জরুরি", "অবশ্যই", "আজ", "আগামীকাল"]
        soon_keywords = ["within", "আগামী", "next", "শিগগির"]

        if any(k in t for k in urgent_keywords):
            return "urgent"
        if any(k in t for k in soon_keywords):
            return "soon"
        return "normal"
