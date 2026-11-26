from crewai import LLM

# ── Base connection settings ──────────────────────────────────────────────────
# Shared by all three per-agent LLM instances in crew_factory.py.
# Do not instantiate this directly in agents — use crew_factory.py which builds
# per-agent instances with individual max_tokens limits.

_BASE = dict(
    model="qwen3.5:2b",
    custom_openai=True,
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    # ── Thinking off ─────────────────────────────────────────────────────────
    # qwen3.5:2b supports thinking=false (confirmed via /api/show).
    # Default is true, which burns tokens on internal chain-of-thought before
    # producing the visible response.  Setting it to false cuts that overhead
    # entirely and is the single biggest speed gain on this model.
    # CrewAI's LLM class exposes `thinking` as a first-class field (it is
    # forwarded verbatim to the Ollama OpenAI-compat endpoint).
    thinking=False,
    # ── Sampling ─────────────────────────────────────────────────────────────
    # The model's default temperature is 1.0.  Lower it to reduce rambling.
    temperature=0.3,
)


def make_llm(max_tokens: int) -> LLM:
    """Return a fresh LLM instance with the given output token cap."""
    return LLM(max_tokens=max_tokens, **_BASE)


# Convenience singleton used by the original agents.py / tasks.py so that
# `python main.py` (terminal workflow) continues to work unchanged.
# It uses the writer's token budget as a safe upper bound.
llm = make_llm(max_tokens=512)
