from fastapi import FastAPI
from app.auth import router as auth_router
from app.users import router as user_router
from app.patients import router as patient_router
from app.reports import router as report_router
from app.database import init_db
from app import summarizer
import uvicorn


app = FastAPI(title="Medical Summarizer API")


# Correct router names
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(patient_router)
app.include_router(report_router)


@app.on_event("startup")
async def startup_event():
    # initialize DB
    await init_db()
    # preload model asynchronously
    import asyncio
    loop = asyncio.get_event_loop()
    loop.run_in_executor(None, summarizer.load_model)


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=int(__import__('os').environ.get('PORT', 8000)), reload=True)
