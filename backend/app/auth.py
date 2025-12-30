from fastapi import APIRouter, HTTPException, status, Depends
from app.database import database
from app.utils.hashing import Hash
from app.utils.jwt_handler import create_access_token, verify_token
from app.models.user_model import UserCreate, Token
from bson.objectid import ObjectId
from google.oauth2 import id_token
from google.auth.transport import requests

router = APIRouter(prefix="/auth", tags=["auth"])




@router.post("/signup", status_code=201)
async def signup(user: UserCreate):
    users = database["users"]
    existing = await users.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")


    hashed = Hash.bcrypt(user.password)
    doc = {
        "email": user.email,
        "full_name": user.full_name,
        "password": hashed,
        "created_at": None
    }
    res = await users.insert_one(doc)
    return {"id": str(res.inserted_id), "email": user.email}




@router.post("/login", response_model=Token)
async def login(form_data: UserCreate):
    users = database["users"]
    user = await users.find_one({"email": form_data.email})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    if not Hash.verify(user["password"], form_data.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")


    token = create_access_token({"user_id": str(user["_id"]), "email": user["email"]})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/google-login")
async def google_login(data: dict):
    token = data.get("token")

    try:
        # verify Google token
        idinfo = id_token.verify_oauth2_token(token, requests.Request())

        email = idinfo["email"]
        name = idinfo.get("name", "")

        users = database["users"]
        user = await users.find_one({"email": email})

        # If user does not exist → create new
        if not user:
            doc = {
                "email": email,
                "full_name": name,
                "password": None,
            }
            res = await users.insert_one(doc)
            user_id = str(res.inserted_id)
        else:
            user_id = str(user["_id"])

        access_token = create_access_token({"user_id": user_id, "email": email})

        return {"access_token": access_token, "token_type": "bearer"}

    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail="Invalid Google Token")