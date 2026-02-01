import json
import sys
from controllers.analyze_controller import AnalyzeController
from controllers.train_controller import TrainController

def run_train():
    trainer = TrainController()
    report = trainer.train_and_save()
    print("=== Training Complete ===")
    print(report)
    print("Saved model to artifacts/classifier.pkl")

def run_analyze():
    print("=== Smart Doc Assistant ===")
    print("Paste notice text. End with an empty line:\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "":
            break
        lines.append(line)

    text = "\n".join(lines).strip()
    if not text:
        print("No input provided.")
        return

    controller = AnalyzeController()
    result = controller.analyze(text)

    print("\n--- Output ---")
    print(json.dumps(result, ensure_ascii=False, indent=2))

def main():
    if len(sys.argv) >= 2 and sys.argv[1].lower() == "train":
        run_train()
    else:
        run_analyze()

if __name__ == "__main__":
    main()
