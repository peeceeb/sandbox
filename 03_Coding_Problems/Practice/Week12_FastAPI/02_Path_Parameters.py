from fastapi import Path, FastAPI
from uuid import UUID

app=FastAPI()

@app.get("/users/{user_id}")
async def read_user(user_id: UUID):
    return {"user_id": user_id}