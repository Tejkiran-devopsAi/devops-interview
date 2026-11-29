
import os

import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Message Reversal API")

SOURCE_API_URL = os.getenv(
    "SOURCE_API_URL",
    "https://app1:8000/api/message"
)


@app.get("/api/reverse")
async def reverse_message():
    try:
        async with httpx.AsyncClient(
            verify=os.getenv("CA_CERT_PATH", "/certs/ca.crt"),
            timeout=10.0
        ) as client:

            response = await client.get(SOURCE_API_URL)
            response.raise_for_status()

            data = response.json()
            data["message"] = data["message"][::-1]

            return data

    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Source API request failed: {str(exc)}"
        )


@app.get("/health")
async def health():
    return {"status": "healthy"}
