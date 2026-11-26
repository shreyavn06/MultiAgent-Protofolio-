import streamlit as st
from datetime import datetime
import os
import glob

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Reset & base ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Background */
.stApp {
    background: #09090f;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0d0d1a !important;
    border-right: 1px solid #1e1e3a !important;
}
[data-testid="stSidebar"] > div:first-child {
    padding: 0;
}

/* ── Main content block ── */
.block-container {
    padding: 2.5rem 2.5rem 4rem 2.5rem !important;
    max-width: 1100px !important;
}

/* ── Cards ── */
.panel {
    background: #0f0f20;
    border: 1px solid #1e1e3a;
    border-radius: 14px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.25rem;
}
.panel-purple {
    background: linear-gradient(135deg, #12102a 0%, #0f0f20 100%);
    border: 1px solid #2e2060;
}

/* ── Agent cards ── */
.agent-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.25rem 0;
}
.agent-card {
    background: #0f0f20;
    border: 1px solid #1e1e3a;
    border-radius: 12px;
    padding: 1.25rem 1.4rem;
    position: relative;
    overflow: hidden;
}
.agent-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 12px 12px 0 0;
}
.agent-card.researcher::before { background: linear-gradient(90deg, #6c63ff, #a78bfa); }
.agent-card.analyst::before   { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
.agent-card.writer::before    { background: linear-gradient(90deg, #10b981, #34d399); }

.agent-icon { font-size: 1.6rem; margin-bottom: 0.5rem; }
.agent-role {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.25rem;
}
.agent-role.researcher { color: #a78bfa; }
.agent-role.analyst    { color: #60a5fa; }
.agent-role.writer     { color: #34d399; }

.agent-name {
    font-size: 1rem;
    font-weight: 600;
    color: #e2e8f0;
    margin-bottom: 0.4rem;
}
.agent-desc {
    font-size: 0.8rem;
    color: #64748b;
    line-height: 1.5;
}

/* Status badges */
.badge {
    display: inline-block;
    padding: 0.2rem 0.65rem;
    border-radius: 20px;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    margin-top: 0.75rem;
}
.badge-idle    { background: #1e1e3a; color: #64748b; }
.badge-running { background: #1e3a5f; color: #60a5fa; }
.badge-done    { background: #064e3b; color: #34d399; }

/* ── Typography ── */
.heading-xl {
    font-size: 2.4rem;
    font-weight: 700;
    color: #f1f5f9;
    line-height: 1.2;
    margin-bottom: 0.5rem;
}
.heading-xl span {
    background: linear-gradient(90deg, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.subtitle {
    font-size: 1rem;
    color: #64748b;
    margin-bottom: 2rem;
}
.section-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 0.75rem;
}

/* ── Input override ── */
.stTextInput > div > div > input {
    background: #0f0f20 !important;
    border: 1px solid #2e2060 !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    caret-color: #818cf8;
}
.stTextInput > div > div > input:focus {
    border-color: #6c63ff !important;
    box-shadow: 0 0 0 3px rgba(108, 99, 255, 0.15) !important;
}
.stTextInput > label { color: #94a3b8 !important; font-size: 0.85rem !important; }

/* ── Button override ── */
.stButton > button {
    background: linear-gradient(135deg, #6c63ff 0%, #a855f7 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    padding: 0.65rem 2rem !important;
    letter-spacing: 0.03em;
    transition: opacity 0.2s;
    width: 100%;
}
.stButton > button:hover { opacity: 0.88 !important; }
.stButton > button:disabled {
    background: #1e1e3a !important;
    color: #3f3f6a !important;
}

/* Download button */
.stDownloadButton > button {
    background: #0f0f20 !important;
    color: #a78bfa !important;
    border: 1px solid #2e2060 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    width: auto !important;
}
.stDownloadButton > button:hover {
    background: #1a1a35 !important;
    border-color: #6c63ff !important;
}

/* ── Report viewer ── */
.report-section {
    margin-bottom: 1.5rem;
}
.report-section-title {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #818cf8;
    border-left: 3px solid #6c63ff;
    padding-left: 0.6rem;
    margin-bottom: 0.6rem;
}
.report-body {
    font-size: 0.9rem;
    color: #cbd5e1;
    line-height: 1.8;
    white-space: pre-wrap;
    word-wrap: break-word;
}

/* ── Sidebar nav ── */
.nav-logo {
    padding: 1.75rem 1.5rem 1rem 1.5rem;
    border-bottom: 1px solid #1e1e3a;
    margin-bottom: 1rem;
}
.nav-logo-text {
    font-size: 1.1rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #e2e8f0;
}
.nav-logo-sub {
    font-size: 0.7rem;
    color: #475569;
    letter-spacing: 0.05em;
    margin-top: 0.1rem;
}
.nav-item {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.6rem 1.5rem;
    font-size: 0.875rem;
    font-weight: 500;
    color: #64748b;
    cursor: pointer;
    border-radius: 0;
    transition: all 0.15s;
    border-left: 3px solid transparent;
    text-decoration: none;
}
.nav-item.active {
    color: #a78bfa;
    background: #12102a;
    border-left-color: #6c63ff;
}
.nav-item:hover { color: #e2e8f0; background: #0f0f1a; }

.model-status {
    margin: 1.5rem;
    padding: 0.9rem 1rem;
    background: #0f0f20;
    border: 1px solid #1e1e3a;
    border-radius: 10px;
}
.model-status-title {
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 0.5rem;
}
.model-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.3rem;
}
.model-name { font-size: 0.8rem; color: #94a3b8; }
.dot-green {
    width: 7px; height: 7px;
    background: #34d399;
    border-radius: 50%;
    display: inline-block;
    margin-right: 0.4rem;
    box-shadow: 0 0 6px #34d399;
}

/* ── Recent reports ── */
.report-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.65rem 0;
    border-bottom: 1px solid #1a1a2e;
    font-size: 0.83rem;
}
.report-row:last-child { border-bottom: none; }
.report-filename { color: #94a3b8; }
.report-date { color: #475569; font-size: 0.75rem; }

/* ── Spinner ── */
[data-testid="stSpinner"] p { color: #818cf8 !important; }

/* ── Selectbox / radio for nav ── */
[data-testid="stRadio"] > label { display: none; }
[data-testid="stRadio"] div[role="radiogroup"] {
    gap: 0 !important;
    flex-direction: column !important;
}
[data-testid="stRadio"] label[data-baseweb="radio"] {
    padding: 0.6rem 1.5rem !important;
    font-size: 0.875rem !important;
    font-weight: 500 !important;
    color: #64748b !important;
    border-left: 3px solid transparent;
}
[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    color: #a78bfa !important;
    background: #12102a !important;
    border-left: 3px solid #6c63ff !important;
}

/* Success / info message */
[data-testid="stAlert"] {
    background: #0a1628 !important;
    border: 1px solid #1e3a5f !important;
    border-radius: 10px !important;
    color: #60a5fa !important;
}

/* Divider */
hr { border-color: #1e1e3a !important; }
</style>
""", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────────

def load_reports():
    """Return list of (filename, filepath, mtime) sorted newest first."""
    reports_dir = os.path.join(os.path.dirname(__file__), "reports")
    files = glob.glob(os.path.join(reports_dir, "*.txt"))
    result = []
    for fp in files:
        fname = os.path.basename(fp)
        mtime = os.path.getmtime(fp)
        result.append((fname, fp, mtime))
    result.sort(key=lambda x: x[2], reverse=True)
    return result


def parse_report_sections(text: str) -> dict:
    """
    Try to split the report into named sections.
    Falls back gracefully if the LLM didn't use headings.
    """
    keywords = ["Introduction", "Key Findings", "Analysis", "Challenges", "Conclusion"]
    sections = {}
    lower = text.lower()
    positions = []
    for kw in keywords:
        idx = lower.find(kw.lower())
        if idx != -1:
            positions.append((idx, kw))
    positions.sort(key=lambda x: x[0])

    if not positions:
        return {"Report": text.strip()}

    for i, (start, kw) in enumerate(positions):
        end = positions[i + 1][0] if i + 1 < len(positions) else len(text)
        body = text[start + len(kw):end].lstrip(":").strip()
        sections[kw] = body

    return sections


def agent_card(icon, role_class, role_label, name, description, status="idle"):
    badge_map = {
        "idle":    ("badge-idle",    "● Idle"),
        "running": ("badge-running", "◉ Running"),
        "done":    ("badge-done",    "✓ Complete"),
    }
    badge_cls, badge_txt = badge_map.get(status, badge_map["idle"])
    return f"""
    <div class="agent-card {role_class}">
        <div class="agent-icon">{icon}</div>
        <div class="agent-role {role_class}">{role_label}</div>
        <div class="agent-name">{name}</div>
        <div class="agent-desc">{description}</div>
        <span class="badge {badge_cls}">{badge_txt}</span>
    </div>
    """


# ── Session state ─────────────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = "Research Workspace"
if "report_text" not in st.session_state:
    st.session_state.report_text = None
if "report_filename" not in st.session_state:
    st.session_state.report_filename = None
if "agent_statuses" not in st.session_state:
    st.session_state.agent_statuses = {"researcher": "idle", "analyst": "idle", "writer": "idle"}
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""
if "is_running" not in st.session_state:
    st.session_state.is_running = False


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="nav-logo">
        <div class="nav-logo-text">✦ RESEARCH AI</div>
        <div class="nav-logo-sub">Multi-Agent Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "nav",
        ["Research Workspace", "Reports", "About"],
        index=["Research Workspace", "Reports", "About"].index(st.session_state.page),
        label_visibility="collapsed",
    )
    st.session_state.page = page

    st.markdown("""
    <div class="model-status">
        <div class="model-status-title">Local Model</div>
        <div class="model-row">
            <span class="model-name">⬡ Ollama</span>
            <span><span class="dot-green"></span><span style="font-size:0.72rem;color:#34d399">Active</span></span>
        </div>
        <div class="model-row">
            <span class="model-name">◈ Llama 2</span>
            <span style="font-size:0.72rem;color:#475569">llama2:latest</span>
        </div>
        <div style="margin-top:0.6rem;font-size:0.7rem;color:#334155;line-height:1.5;">
            Running locally · No data leaves your machine
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Research Workspace
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.page == "Research Workspace":

    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="heading-xl">Your AI <span>Research Workspace</span></div>
    <div class="subtitle">
        Enter a topic and your three-agent crew — Researcher, Analyst, and Writer — will
        produce a structured report, entirely on your local machine.
    </div>
    """, unsafe_allow_html=True)

    # ── Agent cards (status reflects last run) ────────────────────────────────
    st.markdown('<div class="section-label">Your Crew</div>', unsafe_allow_html=True)
    statuses = st.session_state.agent_statuses
    st.markdown(f"""
    <div class="agent-grid">
        {agent_card("🔍", "researcher", "Researcher", "Research Specialist",
                    "Gathers key facts, examples and limitations on any topic.",
                    statuses["researcher"])}
        {agent_card("📊", "analyst", "Analyst", "Research Analyst",
                    "Identifies insights, patterns, benefits and challenges.",
                    statuses["analyst"])}
        {agent_card("✍️", "writer", "Writer", "Report Writer",
                    "Structures findings into a clear, professional report.",
                    statuses["writer"])}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # ── Input panel ───────────────────────────────────────────────────────────
    st.markdown('<div class="panel panel-purple">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Research Topic</div>', unsafe_allow_html=True)

    topic = st.text_input(
        "topic_input",
        placeholder="e.g. Artificial Intelligence in Healthcare",
        label_visibility="collapsed",
        value=st.session_state.last_topic,
    )
    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    run = st.button("⚡  Start Research", disabled=not topic.strip() or st.session_state.is_running)
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Execution ─────────────────────────────────────────────────────────────
    if run and topic.strip() and not st.session_state.is_running:
        st.session_state.last_topic = topic.strip()
        st.session_state.is_running = True
        st.session_state.agent_statuses = {"researcher": "running", "analyst": "running", "writer": "running"}

        from crew_factory import create_research_crew

        try:
            with st.spinner("Agents are working… this takes a few minutes with a local LLM."):
                result = create_research_crew().kickoff(inputs={"topic": topic.strip()})

            report_text = str(result)

            # Persist
            os.makedirs("reports", exist_ok=True)
            filename = datetime.now().strftime("report_%Y%m%d_%H%M%S.txt")
            filepath = os.path.join("reports", filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(report_text)

            st.session_state.report_text = report_text
            st.session_state.report_filename = filename
            st.session_state.agent_statuses = {"researcher": "done", "analyst": "done", "writer": "done"}
        finally:
            # Always release the guard so the button re-enables after a run
            # (whether it succeeded or raised an exception).
            st.session_state.is_running = False

        st.rerun()

    # ── Report viewer ─────────────────────────────────────────────────────────
    if st.session_state.report_text:
        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Generated Report</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        sections = parse_report_sections(st.session_state.report_text)
        section_icons = {
            "Introduction":  "◈",
            "Key Findings":  "◎",
            "Analysis":      "◉",
            "Challenges":    "◇",
            "Conclusion":    "✦",
            "Report":        "✦",
        }
        for title, body in sections.items():
            icon = section_icons.get(title, "▸")
            st.markdown(f"""
            <div class="report-section">
                <div class="report-section-title">{icon} {title}</div>
                <div class="report-body">{body}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # Download
        st.markdown("<div style='height:0.25rem'></div>", unsafe_allow_html=True)
        st.download_button(
            label="⬇  Download Report",
            data=st.session_state.report_text,
            file_name=st.session_state.report_filename,
            mime="text/plain",
        )


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Reports
# ══════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "Reports":

    st.markdown("""
    <div class="heading-xl">Saved <span>Reports</span></div>
    <div class="subtitle">All reports generated in this workspace, newest first.</div>
    """, unsafe_allow_html=True)

    reports = load_reports()

    if not reports:
        st.markdown("""
        <div class="panel" style="text-align:center;padding:3rem;color:#475569;">
            No reports yet. Run a research topic from the Workspace to generate one.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="section-label">{len(reports)} report{"s" if len(reports) != 1 else ""} found</div>',
                    unsafe_allow_html=True)

        for fname, fpath, mtime in reports:
            dt = datetime.fromtimestamp(mtime).strftime("%b %d, %Y · %H:%M")
            # Strip the prefix/suffix to guess topic
            display = fname.replace("report_", "").replace(".txt", "")

            with st.expander(f"📄  {fname}  —  {dt}"):
                content = open(fpath, "r", encoding="utf-8").read()
                sections = parse_report_sections(content)
                section_icons = {
                    "Introduction": "◈", "Key Findings": "◎",
                    "Analysis": "◉",    "Challenges": "◇",
                    "Conclusion": "✦",  "Report": "✦",
                }
                st.markdown('<div class="panel">', unsafe_allow_html=True)
                for title, body in sections.items():
                    icon = section_icons.get(title, "▸")
                    st.markdown(f"""
                    <div class="report-section">
                        <div class="report-section-title">{icon} {title}</div>
                        <div class="report-body">{body}</div>
                    </div>
                    """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

                st.download_button(
                    label="⬇  Download",
                    data=content,
                    file_name=fname,
                    mime="text/plain",
                    key=f"dl_{fname}",
                )


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: About
# ══════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "About":

    st.markdown("""
    <div class="heading-xl">About <span>This Project</span></div>
    <div class="subtitle">A local, privacy-first multi-agent research system.</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel panel-purple">
        <div class="section-label">How it works</div>
        <div class="report-body">
This dashboard runs a three-agent CrewAI pipeline entirely on your machine using Ollama.
No data is sent to any external API.

<b style="color:#a78bfa">1. Research Specialist</b>
   Gathers key facts, examples and stated limitations about your topic.

<b style="color:#60a5fa">2. Research Analyst</b>
   Receives the researcher's output and identifies insights, patterns, benefits and challenges.

<b style="color:#34d399">3. Report Writer</b>
   Uses both prior outputs to produce a concise structured report under 400 words.
        </div>
    </div>

    <div class="panel" style="margin-top:1rem;">
        <div class="section-label">Stack</div>
        <div class="report-body">
<b style="color:#e2e8f0">Framework  </b> CrewAI (sequential crew)
<b style="color:#e2e8f0">LLM        </b> Llama 2 via Ollama (local, llama2:latest)
<b style="color:#e2e8f0">Frontend   </b> Streamlit
<b style="color:#e2e8f0">Storage    </b> Plain .txt files in reports/
        </div>
    </div>

    <div class="panel" style="margin-top:1rem;">
        <div class="section-label">Tips</div>
        <div class="report-body">
• Generation takes 3–10 minutes depending on your hardware — the LLM runs locally.
• Switch to <b style="color:#a78bfa">llama3.2:latest</b> in llm_config.py for faster, higher-quality output.
• The terminal workflow (<b style="color:#a78bfa">python main.py</b>) continues to work independently.
• Reports are saved to the <b style="color:#a78bfa">reports/</b> folder and appear in the Reports page.
        </div>
    </div>
    """, unsafe_allow_html=True)
