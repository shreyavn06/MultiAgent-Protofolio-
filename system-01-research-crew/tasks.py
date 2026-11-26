from crewai import Task
from agents import researcher, analyst, writer

research_task = Task(
    description=(
        "Research the topic: {topic}. "
        "List up to 5 key facts and 2 real-world examples. "
        "Note one or two limitations. Be concise — 200 words maximum."
    ),
    expected_output=(
        "A bullet-point list of key facts and examples about the topic, "
        "under 200 words, with a brief limitations note."
    ),
    agent=researcher,
)

analysis_task = Task(
    description=(
        "Review the researcher's findings on {topic}. "
        "Identify the 3 most important insights, 2 benefits, and 2 challenges. "
        "Be concise — 150 words maximum."
    ),
    expected_output=(
        "A concise analysis listing 3 key insights, 2 benefits, and 2 challenges, "
        "under 150 words."
    ),
    agent=analyst,
    context=[research_task],
)

writing_task = Task(
    description=(
        "Write a research report on {topic} using the analysis provided. "
        "Structure: Introduction (2 sentences), Key Findings (3 bullets), "
        "Challenges (2 bullets), Conclusion (2 sentences). "
        "350 words maximum."
    ),
    expected_output=(
        "A structured report with Introduction, Key Findings, Challenges, "
        "and Conclusion sections, under 350 words."
    ),
    agent=writer,
    context=[analysis_task],
)
