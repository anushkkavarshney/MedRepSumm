from fastapi import APIRouter, Depends, HTTPException
from app.models.patient_model import PatientCreate, PatientOut
from app.database import database
from app.users import get_current_user
from bson.objectid import ObjectId


router = APIRouter(prefix="/patients", tags=["patients"])




@router.post("/", response_model=PatientOut)
async def create_patient(payload: PatientCreate, user=Depends(get_current_user)):
    doc = payload.dict()
    doc["user_id"] = str(user["_id"])
    res = await database["patients"].insert_one(doc)
    doc["_id"] = str(res.inserted_id)
    doc["user_id"] = str(doc["user_id"])
    return doc




@router.get("/", response_model=list[PatientOut])
async def list_patients(user=Depends(get_current_user)):
    cursor = database["patients"].find({"user_id": str(user["_id"])})
    results = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        results.append(doc)
    return results

