from agents.classifier_agent import classify
from agents.root_cause_agent import root_cause
from agents.resolution_agent import resolve

async def run_workflow(incident):

    cls = classify(incident.message)
    rc = root_cause(incident.logs)
    res = resolve(incident.message, rc)

    return {
        "classification": cls,
        "root_cause": rc,
        "resolution": res
    }