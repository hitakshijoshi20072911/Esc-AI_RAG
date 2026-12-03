from __future__ import annotations

import json
import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

def read_setting(name: str, default: str = "") -> str:
    value = os.getenv(name, default)
    try:
        return str(st.secrets.get(name, value))
    except (FileNotFoundError, AttributeError, KeyError):
        return value


API_URL = read_setting("ESCAI_API_URL", "http://127.0.0.1:8000").rstrip("/")
API_TOKEN = read_setting("ESCAI_API_TOKEN", "")
HEADERS = {"X-API-Key": API_TOKEN} if API_TOKEN else {}

st.set_page_config(page_title="ESCAI · Exercise Report Assistant", page_icon="🗂️", layout="wide")
st.title("ESCAI")
st.caption("Evidence-grounded drafting for fictional, unclassified exercise reports · Human review required")

with st.sidebar:
    st.subheader("Service status")
    try:
        health = requests.get(f"{API_URL}/health", timeout=5).json()
        if health.get("status") == "ok":
            if health.get("generation_enabled"):
                st.success(f"Ready · {health.get('indexed_chunks', 0):,} indexed chunks")
                st.caption(f"Generator: {health.get('llm_model', 'configured model')}")
            else:
                st.warning("Retrieval ready · LLM generation disabled (configure GROQ_API_KEY)")
        else:
            st.warning("API is running, but the RAG pipeline is not ready")
            st.caption(str(health.get("reason", "Run PDF ingestion and configure the model key")))
    except requests.RequestException:
        st.error("Cannot reach FastAPI. Start the API on port 8000.")
    st.divider()
    st.caption("This prototype is not for real-world operational decisions, classified material, or autonomous release.")

input_col, output_col = st.columns([0.95, 1.05], gap="large")
with input_col:
    st.subheader("Exercise scenario")
    inject_type = st.selectbox("Report type", ["INTREP", "SITREP", "CASREP", "MEDIA"])
    scenario = st.text_area(
        "Scenario facts",
        height=250,
        placeholder="Describe only the facts in your fictional exercise scenario. Unknown fields will remain Not Provided.",
        help="Do not enter classified, sensitive, personal, or real-world operational information.",
    )
    temperature = st.slider("Generation temperature", 0.0, 0.5, 0.2, 0.05)
    top_k = st.slider("Doctrinal passages", 1, 5, 3)
    generate = st.button("Generate draft", type="primary", use_container_width=True)

if generate:
    if len(scenario.strip()) < 20:
        st.error("Enter at least 20 characters of scenario text.")
    else:
        try:
            with st.spinner("Retrieving evidence and drafting the report…"):
                response = requests.post(
                    f"{API_URL}/v1/generate",
                    headers=HEADERS,
                    json={
                        "scenario": scenario,
                        "inject_type": inject_type,
                        "top_k_doctrine": top_k,
                        "temperature": temperature,
                    },
                    timeout=180,
                )
            response.raise_for_status()
            st.session_state["last_result"] = response.json()
        except requests.HTTPError as exc:
            message = exc.response.text[:1_000] if exc.response is not None else str(exc)
            st.error(f"Generation request failed: {message}")
        except requests.Timeout:
            st.error("The request timed out. Check the API logs and provider status before retrying.")
        except requests.RequestException as exc:
            st.error(f"Could not contact the API: {exc}")

with output_col:
    st.subheader("Draft and evidence")
    result = st.session_state.get("last_result")
    if not result:
        st.info("Your generated draft, sources and validation checks will appear here.")
    else:
        validation = result.get("validation", {})
        if validation.get("passed"):
            st.success("Structural checks passed · Human review still required")
        else:
            st.warning("One or more structural checks failed")
        st.text_area("Generated report", value=result.get("output", ""), height=360, key="draft_output")
        st.caption(
            f"Run {result.get('run_id', 'unknown')} · Model {result.get('model', 'unknown')} · "
            f"Total latency {result.get('latency_ms', {}).get('total', 'N/A')} ms"
        )
        st.download_button(
            "Download run JSON",
            data=json.dumps(result, indent=2, ensure_ascii=False),
            file_name=f"escai_{result.get('inject_type', 'report').lower()}_{result.get('run_id', 'run')}.json",
            mime="application/json",
            use_container_width=True,
        )
        st.download_button(
            "Download report text",
            data=st.session_state.get("draft_output", result.get("output", "")),
            file_name=f"escai_{result.get('inject_type', 'report').lower()}.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.markdown("**Validation details**")
        for error in validation.get("errors", []):
            st.error(error)
        for warning in validation.get("warnings", []):
            st.warning(warning)
        st.json(validation.get("checks", {}), expanded=False)

        st.markdown("**Retrieved doctrine passages**")
        sources = result.get("doctrine_sources", [])
        if not sources:
            st.warning("No source passages were retrieved. Do not treat doctrinal claims as grounded.")
        for index, source in enumerate(sources, start=1):
            title = f"[DOC-{index}] {source.get('doctrinal_ref', source['source_file'])} · PDF page {source['pdf_page_index']}"
            with st.expander(title):
                st.caption(
                    f"Document: {source.get('document_title', source['source_file'])} · Publisher: {source.get('publisher', 'Unknown')} · Type: {source.get('doctrine_type')} · "
                    f"Section: {source.get('section_title') or 'Not identified'} · Doctrinal ref: {source.get('doctrinal_page_ref') or 'Not identified'} · "
                    f"Chunk: {source['chunk_id']}"
                )
                st.write(source["text"])
                st.json(source.get("scores", {}), expanded=False)

        st.markdown("**Human feedback**")
        feedback_col1, feedback_col2 = st.columns([1, 2])
        with feedback_col1:
            rating = st.radio("Was this useful?", ["up", "down"], horizontal=True, key="feedback_rating")
        with feedback_col2:
            comment = st.text_input("Optional note", key="feedback_comment")
        if st.button("Submit feedback"):
            try:
                feedback_response = requests.post(
                    f"{API_URL}/v1/feedback",
                    headers=HEADERS,
                    json={"run_id": result["run_id"], "rating": rating, "comment": comment},
                    timeout=10,
                )
                feedback_response.raise_for_status()
                st.success("Feedback saved")
            except requests.RequestException as exc:
                st.error(f"Feedback could not be saved: {exc}")

st.divider()
with st.expander("Recent runs"):
    try:
        history_response = requests.get(f"{API_URL}/v1/history?limit=10", headers=HEADERS, timeout=5)
        history_response.raise_for_status()
        for item in history_response.json().get("items", []):
            with st.expander(f"{item.get('inject_type')} · {item.get('created_at')} · {item.get('run_id')}"):
                st.write(item.get("scenario", ""))
                st.text(item.get("output", ""))
    except requests.RequestException:
        st.caption("History is unavailable until the API and database are ready.")
