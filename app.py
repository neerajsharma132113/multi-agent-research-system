import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Space+Grotesk:wght@500;700&display=swap');

  /* Base */
  html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
  }

  /* Hide default Streamlit chrome */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding: 2.5rem 3rem 4rem; max-width: 1100px; }

  /* ── Header ── */
  .rh-header {
    display: flex;
    align-items: baseline;
    gap: 0.6rem;
    margin-bottom: 0.25rem;
  }
  .rh-header h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: #0f172a;
    margin: 0;
    letter-spacing: -0.5px;
  }
  .rh-badge {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    background: #e0f2fe;
    color: #0369a1;
    padding: 3px 8px;
    border-radius: 20px;
    vertical-align: middle;
  }
  .rh-sub {
    color: #64748b;
    font-size: 0.93rem;
    margin-bottom: 2rem;
  }

  /* ── Pipeline step cards ── */
  .step-card {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    padding: 1rem 1.2rem;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    margin-bottom: 0.6rem;
    background: #f8fafc;
    transition: background 0.2s;
  }
  .step-card.active  { background: #eff6ff; border-color: #93c5fd; }
  .step-card.done    { background: #f0fdf4; border-color: #86efac; }
  .step-card.error   { background: #fff1f2; border-color: #fca5a5; }

  .step-icon { font-size: 1.4rem; line-height: 1; margin-top: 2px; }
  .step-meta { flex: 1; }
  .step-label {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.92rem;
    font-weight: 600;
    color: #1e293b;
  }
  .step-desc { font-size: 0.8rem; color: #94a3b8; margin-top: 1px; }

  /* ── Result tabs area ── */
  .result-section {
    margin-top: 2rem;
  }
  .result-label {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #94a3b8;
    margin-bottom: 0.5rem;
  }

  /* ── Search box ── */
  .stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1.5px solid #cbd5e1 !important;
    font-size: 1rem !important;
    padding: 0.6rem 0.9rem !important;
    color: #0f172a !important;
  }
  .stTextInput > div > div > input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.15) !important;
  }

  /* ── Primary button ── */
  div[data-testid="stButton"] > button[kind="primary"] {
    background: #1d4ed8 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.55rem 2rem !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.01em !important;
    transition: background 0.15s !important;
  }
  div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: #1e40af !important;
  }

  /* ── Expander tweaks ── */
  .streamlit-expanderHeader {
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    color: #334155 !important;
  }

  /* ── Divider ── */
  hr { border-color: #e2e8f0; margin: 1.8rem 0; }
</style>
""", unsafe_allow_html=True)


# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="rh-header">
  <h1>Research Agent</h1>
  <span class="rh-badge">Multi-Agent</span>
</div>
<p class="rh-sub">Powered by Search → Scrape → Write → Critique pipeline</p>
""", unsafe_allow_html=True)


# ── Pipeline step renderer ─────────────────────────────────────────────────────
STEPS = [
    ("🔍", "Search Agent",  "Finds recent, reliable information across the web"),
    ("📄", "Reader Agent",  "Scrapes the most relevant source for deep content"),
    ("✍️", "Writer Chain",  "Drafts a structured research report"),
    ("🧐", "Critic Chain",  "Reviews and scores the report quality"),
]

def render_pipeline(statuses: list[str]):
    """statuses: list of 'idle' | 'active' | 'done' | 'error' for each step"""
    for i, (icon, label, desc) in enumerate(STEPS):
        status = statuses[i] if i < len(statuses) else "idle"
        css_cls = f"step-card {status}" if status != "idle" else "step-card"
        spinner = " ⟳" if status == "active" else ""
        st.markdown(f"""
        <div class="{css_cls}">
          <div class="step-icon">{icon}</div>
          <div class="step-meta">
            <div class="step-label">Step {i+1} — {label}{spinner}</div>
            <div class="step-desc">{desc}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)


# ── Main form ─────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1], vertical_alignment="bottom")
with col_input:
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Latest breakthroughs in quantum computing",
        label_visibility="collapsed",
    )
with col_btn:
    run_btn = st.button("Research", type="primary", use_container_width=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ── Pipeline status placeholder ───────────────────────────────────────────────
pipeline_ph = st.empty()

with pipeline_ph.container():
    render_pipeline([])

# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic.")
        st.stop()

    statuses = ["idle"] * 4
    results  = {}
    error_msg = None

    try:
        # Step 1 — Search
        statuses[0] = "active"
        with pipeline_ph.container():
            render_pipeline(statuses)

        from agents import build_search_agent
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        results["search_results"] = search_result["messages"][-1].content
        statuses[0] = "done"

        # Step 2 — Reader
        statuses[1] = "active"
        with pipeline_ph.container():
            render_pipeline(statuses)

        from agents import build_reader_agent
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{results['search_results'][:800]}"
            )]
        })
        results["scraped_content"] = reader_result["messages"][-1].content
        statuses[1] = "done"

        # Step 3 — Writer
        statuses[2] = "active"
        with pipeline_ph.container():
            render_pipeline(statuses)

        from agents import writer_chain
        research_combined = (
            f"SEARCH RESULTS:\n{results['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['scraped_content']}"
        )
        results["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined,
        })
        statuses[2] = "done"

        # Step 4 — Critic
        statuses[3] = "active"
        with pipeline_ph.container():
            render_pipeline(statuses)

        from agents import critic_chain
        results["feedback"] = critic_chain.invoke({"report": results["report"]})
        statuses[3] = "done"

        with pipeline_ph.container():
            render_pipeline(statuses)

    except Exception as e:
        # Mark current active step as error
        for i, s in enumerate(statuses):
            if s == "active":
                statuses[i] = "error"
        with pipeline_ph.container():
            render_pipeline(statuses)
        error_msg = str(e)

    # ── Show error ────────────────────────────────────────────────────────────
    if error_msg:
        st.error(f"**Pipeline error:** {error_msg}")
        st.stop()

    # ── Display results ───────────────────────────────────────────────────────
    st.markdown("<div class='result-section'>", unsafe_allow_html=True)

    tab_report, tab_feedback, tab_raw = st.tabs(["📋 Report", "🧐 Critic Feedback", "🗂 Raw Data"])

    with tab_report:
        st.markdown(f"<p class='result-label'>Generated Report — {topic}</p>", unsafe_allow_html=True)
        report_text = results.get("report", "")
        # Render markdown if it looks like markdown, otherwise plain text
        if any(c in report_text for c in ["#", "**", "- ", "\n\n"]):
            st.markdown(report_text)
        else:
            st.write(report_text)

        st.download_button(
            label="Download report (.md)",
            data=report_text if isinstance(report_text, str) else str(report_text),
            file_name=f"report_{topic[:40].replace(' ','_')}.md",
            mime="text/markdown",
        )

    with tab_feedback:
        st.markdown("<p class='result-label'>Critic Analysis</p>", unsafe_allow_html=True)
        feedback = results.get("feedback", "")
        if any(c in str(feedback) for c in ["#", "**", "- ", "\n\n"]):
            st.markdown(feedback)
        else:
            st.write(feedback)

    with tab_raw:
        st.markdown("<p class='result-label'>Search Results</p>", unsafe_allow_html=True)
        with st.expander("Search Agent output", expanded=False):
            st.text(results.get("search_results", ""))

        st.markdown("<p class='result-label'>Scraped Content</p>", unsafe_allow_html=True)
        with st.expander("Reader Agent output", expanded=False):
            st.text(results.get("scraped_content", ""))

    st.markdown("</div>", unsafe_allow_html=True)