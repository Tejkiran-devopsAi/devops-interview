
from fastapi import FastAPI

app = FastAPI(title="Hello World API")


@app.get("/api/message")
async def get_message():
    return {
        "id": "1",
        "message": "Hello world"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
