from crew_factory import create_research_crew
from datetime import datetime
import os

if __name__ == "__main__":
    topic = input("Enter a research topic: ")

    result = create_research_crew().kickoff(
        inputs={"topic": topic}
    )

    print("\n========== FINAL RESEARCH REPORT ==========\n")
    print(result)

    os.makedirs("reports", exist_ok=True)

    filename = datetime.now().strftime("report_%Y%m%d_%H%M%S.txt")
    filepath = os.path.join("reports", filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(str(result))

    print(f"\nReport saved successfully at: {filepath}")