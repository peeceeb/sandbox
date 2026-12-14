from fastapi import Query, FastAPI

app=FastAPI()

@app.get("/items/")
async def read_items(
    q: str = Query(min_length=3),
    skip: int=0,
    tags: list[str] = Query(min_length=3),
):
    return {"q":q,"tags":tags}