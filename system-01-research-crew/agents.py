from crewai import Agent
from llm_config import llm

researcher = Agent(
    role="Research Specialist",
    goal="Research the given topic and gather useful information",
    backstory="You are an experienced researcher who finds relevant facts and information.",
    llm=llm,
    verbose=True,
    max_iter=1
)

analyst = Agent(
    role="Research Analyst",
    goal="Analyze research findings and identify important insights",
    backstory="You are an analytical expert who evaluates information carefully.",
    llm=llm,
    verbose=True,
    max_iter=1
)

writer = Agent(
    role="Report Writer",
    goal="Create a clear and structured research report",
    backstory="You are a professional writer who creates informative reports.",
    llm=llm,
    verbose=True,
    max_iter=1
)