from fastapi import APIRouter, Depends, HTTPException
from app.models.report_model import ReportCreate
from app.database import database
from app.users import get_current_user
from bson.objectid import ObjectId
from datetime import datetime
from app.summarizer import generate_summary


router = APIRouter(prefix="/reports", tags=["reports"])




@router.post("/", summary="Create report and optionally generate summary")
async def create_report(report: ReportCreate, user=Depends(get_current_user)):
    # validate patient
    pat = await database["patients"].find_one({"_id": ObjectId(report.patient_id)})
    if not pat:
        raise HTTPException(status_code=404, detail="Patient not found")


    doc = {
        "patient_id": report.patient_id,
        "title": report.title,
        "text": report.text,
        "created_at": datetime.utcnow(),
        "summary": None,
        "user_id": str(user["_id"])
    }


    # Insert report doc first
    res = await database["reports"].insert_one(doc)
    doc["_id"] = str(res.inserted_id)


    # Generate summary in thread-pool (generate_summary is async-aware)
    summary = await generate_summary(report.text[:3000])
    if summary:
        await database["reports"].update_one({"_id": ObjectId(doc["_id"])}, {"$set": {"summary": summary}})
    doc["summary"] = summary


    return {"id": doc["_id"], "summary": doc["summary"]}




@router.get("/{report_id}")
async def get_report(report_id: str, user=Depends(get_current_user)):
    rep = await database["reports"].find_one({"_id": ObjectId(report_id), "user_id": str(user["_id"])})
    if not rep:
        raise HTTPException(status_code=404, detail="Not found")
    rep["_id"] = str(rep["_id"])
    return rep




@router.get("/patient/{patient_id}")
async def reports_for_patient(patient_id: str, user=Depends(get_current_user)):
    cursor = database["reports"].find({"patient_id": patient_id, "user_id": str(user["_id"])})
    results = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        results.append(doc)
    return results