from rag.retriever import retrieve
from llm.openai_client import call_openai

def root_cause(logs):
    context = retrieve(logs)

    prompt = f"""
    Logs: {logs}
    Context: {context}

    Find root cause.
    """

    return call_openai(prompt)