

import streamlit as st
from main import app


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="RESEARCH AGENT",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0B1120;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263244;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.subtitle {
    color: #94A3B8;
    font-size: 16px;
    margin-bottom: 30px;
}

.agent-card {
    background: #172033;
    border: 1px solid #2D3B52;
    border-radius: 14px;
    padding: 22px;
    min-height: 155px;
}

.agent-card h3 {
    color: #E2E8F0;
    font-size: 19px;
}

.agent-card p {
    color: #94A3B8;
    font-size: 14px;
}

.result-card {
    background: #172033;
    border: 1px solid #2D3B52;
    border-radius: 14px;
    padding: 22px;
    margin-top: 15px;
}

.stButton > button {
    background: #6366F1;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #4F46E5;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 🔬 RESEARCH AGENT")

    st.caption("Your AI-powered research workspace")

    st.divider()

    st.markdown("### ⚡ Workflow")

    st.markdown("""
    1. Research Analyst
    2. Trend Analyst
    3. Application Analyst
    4. Research Compiler
    5. Final Report Generator
    """)

    st.divider()

    st.markdown("### 🤖 Powered By")

    st.write("LangGraph")
    st.write("LangChain")
    st.write("Groq LLM")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🔬 RESEARCH AGENT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent AI research team. '
    'Discover deeper insights, trends, and real-world applications.</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# AI AGENT CARDS
# --------------------------------------------------

st.markdown("## Meet Your AI Research Team")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="agent-card">
        <h3>📚 Research Analyst</h3>
        <p>Explores fundamentals, background, technical concepts,
        benefits and limitations.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="agent-card">
        <h3>📈 Trend Analyst</h3>
        <p>Studies industry developments, current trends,
        opportunities and future direction.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="agent-card">
        <h3>💡 Application Analyst</h3>
        <p>Identifies practical use cases, industry applications
        and business value.</p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# RESEARCH INPUT
# --------------------------------------------------

st.markdown("---")

st.markdown("## 🚀 Start Your Research")

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Artificial Intelligence, Robotics, Cristiano Ronaldo..."
)

generate = st.button("🚀 Generate Research Report")


# --------------------------------------------------
# RUN LANGGRAPH WORKFLOW
# --------------------------------------------------

if generate:

    if not topic.strip():

        st.warning("Please enter a research topic first.")

    else:

        initial_state = {
            "topic": topic.strip(),
            "research_findings": [],
            "trend_findings": [],
            "application_findings": [],
            "compiled_research": "",
            "final_report": ""
        }

        try:

            with st.spinner(
                "Your AI research team is analyzing the topic. Please wait..."
            ):

                result = app.invoke(initial_state)

            st.success("Research completed successfully!")

            st.markdown("---")

            st.markdown("## 📊 Research Results")

            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📚 Research",
                "📈 Trends",
                "💡 Applications",
                "📝 Compilation",
                "📄 Final Report"
            ])

            with tab1:
                st.markdown("### Research Analyst Findings")

                for finding in result.get("research_findings", []):
                    st.markdown(finding)

            with tab2:
                st.markdown("### Trend Analyst Findings")

                for finding in result.get("trend_findings", []):
                    st.markdown(finding)

            with tab3:
                st.markdown("### Application Analyst Findings")

                for finding in result.get("application_findings", []):
                    st.markdown(finding)

            with tab4:
                st.markdown("### Compiled Research")

                st.markdown(result.get("compiled_research", ""))

            with tab5:
                st.markdown("### Final Research Report")

                final_report = result.get("final_report", "")

                st.markdown(final_report)

                st.download_button(
                    label="⬇️ Download Research Report",
                    data=final_report,
                    file_name="research_report.md",
                    mime="text/markdown"
                )

        except Exception as e:

            st.error("Something went wrong while generating research.")

            with st.expander("View technical error"):
                st.exception(e)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    "<center style='color:#64748B;'>"
    "RESEARCH AGENT | Built with Python, LangGraph & Groq"
    "</center>",
    unsafe_allow_html=True
)
