"""Web interface. Run: streamlit run app.py"""
import tempfile
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from examples.demo_data import DEMO_PAPERS
from orchestration.orchestrator import ResearchOrchestrator

load_dotenv()
st.set_page_config(page_title="Scientific Discovery Agent")
st.title("Autonomous Multimodal Scientific Discovery Agent")
topic = st.text_input("Research topic", "machine learning in medical diagnosis")
count = st.slider("Papers per source", 1, 10, 5)
pdfs = st.file_uploader("PDF papers (optional)", type="pdf", accept_multiple_files=True)
csv = st.file_uploader("CSV data (optional)", type="csv")
demo = st.checkbox("Demo mode (sample papers, no paper search)")
use_ai = st.checkbox("Use AI (sends text and figures to Google Gemini)", value=True)

if st.button("Run research", type="primary"):
    if not topic.strip():
        st.error("Enter a topic.")
    else:
        with st.spinner("Working..."), tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            paths = []
            for i, upload in enumerate(pdfs or []):
                path = work / f"pdf{i + 1}_{Path(upload.name).name}"
                path.write_bytes(upload.getvalue())
                paths.append(path)
            csv_path = None
            if csv:
                csv_path = work / "data.csv"
                csv_path.write_bytes(csv.getvalue())
            app = ResearchOrchestrator(work / "out", work / "papers.json")
            result = app.run(topic.strip(), count, paths, DEMO_PAPERS if demo else None, csv_path, use_ai)
            st.session_state.report = Path(result["report_path"]).read_text(encoding="utf-8")
            st.session_state.errors = result["errors"]

if "report" in st.session_state:
    for error in st.session_state.errors:
        st.warning(error)
    st.download_button("Download report", st.session_state.report, "research_report.md")
    st.markdown(st.session_state.report)
