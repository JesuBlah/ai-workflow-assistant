from fastapi import APIRouter, UploadFile
import shutil
import os
from ingest import ingest_pdf

router = APIRouter()

os.makedirs("data", exist_ok=True)


@router.post("/upload")
async def upload(file: UploadFile):

    filepath = f"data/{file.filename}"

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    chunks = ingest_pdf(filepath)

    return {
        "status": "uploaded",
        "chunks": chunks
    }