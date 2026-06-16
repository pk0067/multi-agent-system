import streamlit as st
import time
# Import your pipeline function here
from pipeline import run_research_pipeline

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION & STYLING
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Multi-Agent Research Pipeline",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for polished UI components
st.markdown("""
    <style>
    .agent-header {
        font-size: 1.2rem;
        font-weight: bold;
        color: #1E88E5;
        margin-bottom: 5px;
    }
    .status-box {
        padding: 15px;
        border-radius: 5px;
        background-color: #f0f2f6;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SIDEBAR - Configuration & Meta-Information
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("🤖 System Control")
    st.markdown(
        "An advanced multi-agent architecture that automates web searching, content scraping, synthesis, and peer critique.")
    st.divider()

    st.subheader("Pipeline Configuration")
    # Simulated parameters to showcase flexibility on your resume
    model_provider = st.selectbox("LLM Provider", [
                                  "OpenAI (GPT-4o)", "Anthropic (Claude 3.5 Sonnet)", "Groq (Llama 3)"])
    temperature = st.slider("Creativity / Temperature", 0.0, 1.0, 0.3, 0.1)
    max_search_results = st.slider("Max Search Links", 1, 10, 3)

    st.divider()
    st.markdown("### System Architecture")
    st.caption("• **Search Agent:** Queries live web data\n"
               "• **Reader Agent:** Parses & extracts raw content\n"
               "• **Writer Chain:** Synthesizes structured report\n"
               "• **Critic Chain:** Performs rigorous quality analysis")

# -----------------------------------------------------------------------------
# MAIN INTERFACE
# -----------------------------------------------------------------------------
st.title("⚡ Multi-Agent Autonomous Research Engine")
st.markdown("Enter a complex topic below. Watch the specialized agents collaborate in real-time to generate a vetted research dossier.")

# Target input field
topic = st.text_input("Enter Research Topic:",
                      placeholder="e.g., Future of Autonomous eVTOL aircraft regulation 2026")

if st.button("Launch Research Pipeline", type="primary"):
    if not topic.strip():
        st.warning("Please enter a valid topic to begin.")
    else:
        # Visual setup for live tracking
        status_container = st.container()

        with status_container:
            st.subheader("⚙️ Live Agent Execution Logs")

            # --- STEP 1: WEB SEARCH ---
            with st.status("Step 1: Search Agent Initialized...", expanded=True) as s1:
                st.write(
                    "🔍 Searching the web for reliable, recent data sources...")
                try:
                    # In a production app, you might want to refactor your pipeline
                    # to yield intermediate states, but here we run it and unpack results.
                    # (Make sure run_research_pipeline returns the 'state' dictionary)
                    final_state = run_research_pipeline(topic)

                    s1.update(label="Step 1: Web Search Completed!",
                              state="complete")
                except Exception as e:
                    st.error(f"Pipeline execution failed: {e}")
                    st.stop()

            # --- STEP 2: SCRAPE URLS ---
            with st.status("Step 2: Reader Agent Initialized...", expanded=True) as s2:
                st.write("📄 Scraping discovered URLs and stripping noise...")
                # Simulating a slight delay for visual pacing if your actual pipeline is too instantaneous
                time.sleep(0.5)
                s2.update(
                    label="Step 2: Content Extraction Completed!", state="complete")

            # --- STEP 3: WRITE REPORT ---
            with st.status("Step 3: Writer Chain Synthesizing...", expanded=True) as s3:
                st.write(
                    "✍️ Formatting, structuring, and writing the technical report...")
                time.sleep(0.5)
                s3.update(label="Step 3: Draft Generation Completed!",
                          state="complete")

            # --- STEP 4: CRITIQUE ---
            with st.status("Step 4: Critic Chain Evaluating...", expanded=True) as s4:
                st.write(
                    "🧐 Reviewing report against analytical frameworks for improvements...")
                time.sleep(0.5)
                s4.update(label="Step 4: Critique Completed!",
                          state="complete")

        st.success("✅ Research Mission Accomplished successfully!")
        st.balloons()

        st.divider()

        # -----------------------------------------------------------------------------
        # OUTPUT VISUALIZATION TABS
        # -----------------------------------------------------------------------------
        st.subheader("📋 Final Research Dossier")

        tab1, tab2, tab3 = st.tabs(
            ["📄 Final Report", "🧐 Critic Feedback", "🛠️ Raw Agent Data"])

        with tab1:
            st.markdown("### Generated Report")
            # Pulls directly from the state returned by your pipeline code
            report_content = final_state.get('report', 'No report generated.')
            st.info(report_content)

            # Nice resume-friendly feature: Download Report Button
            st.download_button(
                label="📥 Download Report as TXT",
                data=report_content,
                file_name=f"{topic.lower().replace(' ', '_')}_report.txt",
                mime="text/plain"
            )

        with tab2:
            st.markdown("### Peer Review & Evaluation")
            critique_content = final_state.get(
                'critique', 'No critique available.')
            st.warning(critique_content)

        with tab3:
            st.markdown("### Intermediate State Data")
            st.caption(
                "Inspect the exact outputs passed between agents inside the state machine.")

            with st.expander("View Search Result Payload"):
                st.write(final_state.get(
                    'search_result', 'No search results.'))

            with st.expander("View Scraped Content Payload (Truncated)"):
                st.text(final_state.get(
                    'scraped_content', 'No content scraped.'))
