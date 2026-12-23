from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.database.postgres import get_db

app = FastAPI(title="AI Agent Platform")

@app.get("/")
async def home():
    return {"message": "FastAPI running"}

@app.get("/db-check")
async def db_check(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text("SELECT version()"))
    return {"database": result.scalar()}