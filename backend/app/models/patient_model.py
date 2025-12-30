from pydantic import BaseModel, Field
from typing import Optional




class PatientCreate(BaseModel):
    name: str
    age: Optional[int]
    gender: Optional[str]
    notes: Optional[str]




class PatientOut(BaseModel):
    id: str = Field(..., alias="_id")
    user_id: str
    name: str
    age: Optional[int]
    gender: Optional[str]
    notes: Optional[str]


    class Config:
        allow_population_by_field_name = True
        json_encoders = {"_id": str}