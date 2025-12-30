from pydantic import BaseModel, EmailStr, Field
from typing import Optional
class UserCreate(BaseModel):
    email: EmailStr
    full_name: Optional[str]
    password: str



class UserOut(BaseModel):
    id: str = Field(..., alias="_id")
    email: EmailStr
    full_name: Optional[str]


    class Config:
        allow_population_by_field_name = True
        json_encoders = {"_id": str}




class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"