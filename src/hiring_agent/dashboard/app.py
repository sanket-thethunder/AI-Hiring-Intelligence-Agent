"""Streamlit dashboard for the AI Hiring Intelligence Agent."""

from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from hiring_agent.db.session import SessionLocal, init_db

st.set_page_config(page_title="AI Hiring Intelligence Agent", layout="wide")
init_db()

st.title("AI Hiring Intelligence Agent")


@st.cache_data(ttl=30)
def read_sql(query: str) -> pd.DataFrame:
    with SessionLocal() as session:
        return pd.read_sql(text(query), session.bind)


scores_tab, letters_tab, hallucinations_tab, traces_tab, review_tab = st.tabs(
    ["Scores", "Cover Letters", "Hallucinations", "Traces", "Human Review"]
)

with scores_tab:
    scores = read_sql(
        """
        SELECT job_id, score, confidence, variance, matching_skills, gaps, created_at
        FROM fit_scores
        ORDER BY created_at DESC
        LIMIT 100
        """
    )
    st.dataframe(scores, use_container_width=True)

with letters_tab:
    letters = read_sql(
        """
        SELECT job_id, hallucination_flag, content, created_at
        FROM cover_letters
        ORDER BY created_at DESC
        LIMIT 50
        """
    )
    st.dataframe(letters, use_container_width=True)

with hallucinations_tab:
    findings = read_sql(
        """
        SELECT job_id, claim, severity, created_at
        FROM hallucination_log
        ORDER BY created_at DESC
        LIMIT 100
        """
    )
    st.dataframe(findings, use_container_width=True)

with traces_tab:
    traces = read_sql(
        """
        SELECT run_id, node_name, latency_ms, token_estimate, created_at
        FROM agent_traces
        ORDER BY created_at DESC
        LIMIT 200
        """
    )
    st.dataframe(traces, use_container_width=True)

with review_tab:
    review = read_sql(
        """
        SELECT run_id, job_id, reason, status, created_at
        FROM human_review_queue
        ORDER BY created_at DESC
        LIMIT 100
        """
    )
    st.dataframe(review, use_container_width=True)

