import os
from utils.text_cleaner import clean_text
from extractors.common_extractor import CommonExtractor
from models.priority_scorer import PriorityScorer
from models.category_classifier import CategoryClassifier
from extractors.extractor_factory import get_extractor

MODEL_PATH = "artifacts/classifier.pkl"

class AnalyzeController:
    def __init__(self) -> None:
        self.common = CommonExtractor()
        self.priority = PriorityScorer()

        self.classifier = CategoryClassifier()
        if os.path.exists(MODEL_PATH):
            self.classifier.load(MODEL_PATH)
        else:
            self.classifier = None

    def analyze(self, raw_text: str) -> dict:
        text = clean_text(raw_text)

        # Base extraction (always)
        common = self.common.extract(text)
        priority = self.priority.score(text, common.get("dates", []))

        # Category prediction
        category = "other"
        confidence = None  # we can add later

        if self.classifier is not None:
            category = self.classifier.predict(text)

        # Category-specific extraction
        details = {}
        extractor = get_extractor(category)
        if extractor is not None:
            details = extractor.extract_details(text, common)

        return {
            "category": category,
            "confidence": confidence,
            "priority": priority,
            **common,
            "details": details
        }
