from fastapi import APIRouter, Depends, HTTPException
from app.database import database
from app.models.user_model import UserOut
from app.utils.jwt_handler import verify_token
from fastapi import Header
from bson.objectid import ObjectId


router = APIRouter(prefix="/users", tags=["users"])




async def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    scheme, _, token = authorization.partition(" ")
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = await database["users"].find_one({"_id": ObjectId(payload["user_id"])})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user




@router.get("/me", response_model=UserOut)
async def read_me(user=Depends(get_current_user)):
    user["_id"] = str(user["_id"]) if user.get("_id") else None
    return user