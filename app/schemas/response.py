from pydantic import BaseModel
from typing import List, Dict

class AgentResponse(BaseModel):
    request: str
    plan: List[Dict]
    document_path: str