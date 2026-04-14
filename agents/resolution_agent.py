from llm.openai_client import call_openai

def resolve(message, root_cause):
    prompt = f"""
    Incident: {message}
    Root Cause: {root_cause}

    Provide fix.
    """
    return call_openai(prompt)