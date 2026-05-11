from hiring_agent.guardrails.hallucination import detect_unsupported_claims
from hiring_agent.services.embeddings import keyword_overlap


def test_eval_faithfulness_no_unsupported_claims():
    context = "Candidate built Python FastAPI RAG projects with Docker and pytest."
    output = "Candidate built Python FastAPI RAG projects with Docker and pytest."

    assert detect_unsupported_claims(output, context) == []


def test_eval_contextual_recall_keyword_overlap():
    jd = "Need Python FastAPI RAG MCP Docker pytest"
    profile = "Python FastAPI RAG MCP Docker pytest project experience"

    assert keyword_overlap(jd, profile) > 0.7

