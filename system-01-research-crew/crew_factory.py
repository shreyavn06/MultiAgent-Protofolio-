"""
crew_factory.py
---------------
Creates a brand-new set of Agent, Task, and Crew instances for every call.

CrewAI attaches an async executor to each Crew when kickoff() runs. That
executor cannot be reused once it has completed (or been interrupted), so
importing a single module-level crew and calling kickoff() a second time
raises:
    RuntimeError: Executor is already running.

The fix is to never reuse a Crew. This factory builds fresh objects each
time, which is cheap compared to the LLM calls that follow.

Both app.py (Streamlit) and main.py (terminal) import from here.
agents.py, tasks.py, llm_config.py, and main.py are not modified.

Speed optimisations applied here (all via llm_config.make_llm):
  - thinking=False  : skips Qwen3.5's internal chain-of-thought tokens
  - per-agent max_tokens: Researcher 300, Analyst 250, Writer 512
  - temperature=0.3 : reduces repetition / rambling
"""

from crewai import Agent, Task, Crew, Process
from llm_config import make_llm


def create_research_crew() -> Crew:
    """Return a new Crew with freshly constructed agents and tasks."""

    # ── Per-agent LLMs with individual output token caps ──────────────────────
    # Researcher: needs enough room for facts + examples (~200 visible words)
    # Analyst:    summary only, tighter cap (~150 visible words)
    # Writer:     full structured report (~350 visible words)
    # Token-to-word ratio for English is roughly 1.3:1, so multiply word
    # targets by ~1.4 and add a small buffer.
    llm_researcher = make_llm(max_tokens=300)
    llm_analyst    = make_llm(max_tokens=250)
    llm_writer     = make_llm(max_tokens=512)

    # ── Agents ────────────────────────────────────────────────────────────────
    researcher = Agent(
        role="Research Specialist",
        goal="Research the given topic and gather useful information",
        backstory="You are an experienced researcher who finds relevant facts and information.",
        llm=llm_researcher,
        verbose=True,
        max_iter=1,
    )

    analyst = Agent(
        role="Research Analyst",
        goal="Analyze research findings and identify important insights",
        backstory="You are an analytical expert who evaluates information carefully.",
        llm=llm_analyst,
        verbose=True,
        max_iter=1,
    )

    writer = Agent(
        role="Report Writer",
        goal="Create a clear and structured research report",
        backstory="You are a professional writer who creates informative reports.",
        llm=llm_writer,
        verbose=True,
        max_iter=1,
    )

    # ── Tasks ─────────────────────────────────────────────────────────────────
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
        # Only pass the research output — the analyst does not need the full
        # original prompt context, reducing prompt size for this call.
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
        # Pass only the analyst's distilled output, not the raw research.
        # The analyst already incorporated the research, so sending both
        # doubles the input tokens for no quality gain.
        context=[analysis_task],
    )

    # ── Crew ──────────────────────────────────────────────────────────────────
    return Crew(
        agents=[researcher, analyst, writer],
        tasks=[research_task, analysis_task, writing_task],
        process=Process.sequential,
        verbose=True,
    )
