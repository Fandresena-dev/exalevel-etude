from pydantic import BaseModel
from typing import Dict

class UpdateSingleEventDetailRequest(BaseModel):
    updates: Dict[str, str]
    modified_by: str
