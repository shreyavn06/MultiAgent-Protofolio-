# Research AI — Local Multi-Agent Research Assistant

A three-agent CrewAI system that generates structured research reports entirely on your local machine. No external APIs, no data leaving your device.

Enter a topic → three specialized agents research, analyse, and write a report → download it as a TXT file.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![CrewAI](https://img.shields.io/badge/CrewAI-1.15+-purple?style=flat-square)
![Ollama](https://img.shields.io/badge/Ollama-local-green?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67+-red?style=flat-square)

---

## How it works

Three agents run sequentially. Each one receives only the output it needs — no redundant context passing.

| Agent | Role | Output cap |
|---|---|---|
| **Research Specialist** | Gathers key facts, examples and limitations | 300 tokens |
| **Research Analyst** | Distils insights, benefits and challenges | 250 tokens |
| **Report Writer** | Writes a structured report from the analysis | 512 tokens |

The crew uses **Qwen3.5:2b** (or Llama 2) via Ollama with thinking mode disabled, keeping generation fast on consumer hardware.

---

## Features

- **Fully local** — Ollama serves the LLM; nothing is sent to any external service
- **Streamlit dashboard** — dark-themed UI with agent status cards, report viewer, and report history
- **Terminal mode** — run `python main.py` for a plain CLI workflow
- **Per-run crew isolation** — a fresh `Crew` instance is created for every request, preventing the `Executor is already running` error on repeated runs
- **Report persistence** — every report is saved to `reports/` as a timestamped TXT file

---

## Project structure

```
system-01-research-crew/
├── app.py            # Streamlit frontend
├── main.py           # Terminal entry point
├── crew_factory.py   # Builds fresh Agent/Task/Crew instances per run
├── llm_config.py     # Ollama LLM config (thinking=False, per-agent token caps)
├── agents.py         # Agent definitions (used by terminal path)
├── tasks.py          # Task definitions (used by terminal path)
├── reports/          # Saved TXT reports (auto-created)
└── test_llm.py       # Quick Ollama connectivity test
```

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- One of the supported models pulled locally

---

## Setup

**1. Clone the repo**

```bash
git clone <your-repo-url>
cd system-01-research-crew
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install crewai streamlit
```

**4. Pull a model with Ollama**

```bash
# Recommended — fast, thinking-capable
ollama pull qwen3.5:2b

# Alternative
ollama pull llama2
```

**5. Start Ollama** (if it isn't running already)

```bash
ollama serve
```

---

## Usage

### Streamlit dashboard

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser. Enter a research topic and click **Start Research**.

### Terminal

```bash
python main.py
```

You will be prompted to enter a topic. The report prints to the terminal and is saved to `reports/`.

### Test Ollama connectivity

```bash
python test_llm.py
```

---

## Configuration

All LLM settings are in `llm_config.py`.

```python
# Switch model
model="qwen3.5:2b"       # or "llama2:latest"

# Disable thinking (Qwen3.5 only — skips chain-of-thought tokens)
thinking=False

# Output token limits per agent
llm_researcher = make_llm(max_tokens=300)
llm_analyst    = make_llm(max_tokens=250)
llm_writer     = make_llm(max_tokens=512)
```

To use a different model, change `model` in `llm_config.py` and pull it with `ollama pull <model>`.

---

## Performance notes

- **Qwen3.5:2b with thinking=False** is the fastest option — skips internal chain-of-thought generation entirely.
- On Apple Silicon (MLX runner) a full three-agent run takes roughly 1–3 minutes.
- On CPU-only hardware expect 5–15 minutes depending on RAM.
- Llama 2 (7B, GGUF Q4) is slower and produces lower-quality output than Qwen3.5:2b.

---

## License

MIT
