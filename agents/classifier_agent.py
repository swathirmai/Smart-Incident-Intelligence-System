from llm.openai_client import call_openai

def classify(message):
    prompt = f"Classify incident: {message}"
    return call_openai(prompt)