import joblib
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report


class CategoryClassifier:
    def __init__(self) -> None:
        self.pipeline: Pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2),
                max_features=5000
            )),
            ("clf", LinearSVC())
        ])

    def train(self, csv_path: str) -> str:
        df = pd.read_csv(csv_path)
        X = df["text"].astype(str).tolist()
        y = df["category"].astype(str).tolist()

        counts = pd.Series(y).value_counts()
        min_count = int(counts.min())

        # If dataset is too small, train on full data and return a STRING message.
        if min_count < 2 or len(X) < 10:
            self.pipeline.fit(X, y)
            return (
                "Dataset too small for stratified train/test split.\n"
                f"Class counts:\n{counts.to_string()}\n\n"
                "Trained on full dataset (no evaluation yet). "
                "Add at least 2 samples per class (preferably 20+) to get a report."
            )

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        self.pipeline.fit(X_train, y_train)
        y_pred = self.pipeline.predict(X_test)

        report = classification_report(y_test, y_pred, zero_division=0)
        report_str: str = str(report)
        return report_str

    def predict(self, text: str) -> str:
        pred = self.pipeline.predict([text])[0]
        return str(pred)

    def save(self, model_path: str) -> None:
        joblib.dump(self.pipeline, model_path)

    def load(self, model_path: str) -> None:
        self.pipeline = joblib.load(model_path)
