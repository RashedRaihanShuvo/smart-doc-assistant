from models.category_classifier import CategoryClassifier

MODEL_PATH = "artifacts/classifier.pkl"

class TrainController:
    def __init__(self) -> None:
        self.model = CategoryClassifier()

    def train_and_save(self) -> str:
        report = self.model.train("data/labeled_samples.csv")
        self.model.save(MODEL_PATH)
        return report
