from pydantic import BaseModel

class Incident(BaseModel):
    id: str
    severity: str
    message: str
    logs: str