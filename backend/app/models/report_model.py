from pydantic import BaseModel
from typing import Optional




class ReportCreate(BaseModel):
    patient_id: str
    title: Optional[str]
    text: str




class ReportOut(BaseModel):
    id: str
    patient_id: str
    title: Optional[str]
    text: str
    summary: Optional[str]
    created_at: Optional[str]