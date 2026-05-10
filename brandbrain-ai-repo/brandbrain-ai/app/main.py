"""CLI entry point for testing BrandBrain AI."""

from app.agent import BrandBrainAgent


SAMPLE_FILE_PATH = "data/sample_brand_voice.txt"


def main() -> None:
    agent = BrandBrainAgent()

    print("Creating vector store and uploading sample brand document...")
    setup_result = agent.setup_from_file(SAMPLE_FILE_PATH)
    print(f"Setup complete: {setup_result}")

    question = "Analyze this brand and suggest 5 content pillars with reasoning."
    print(f"\nQuestion: {question}\n")

    answer = agent.ask(question)
    print("BrandBrain AI response:\n")
    print(answer)


if __name__ == "__main__":
    main()
