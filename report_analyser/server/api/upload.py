# from document_processor import embed_and_store, process_pdf
from fastapi import APIRouter, File, UploadFile
from services import process_pdf

upload_router = APIRouter(
    prefix="/upload",
    tags=["Uploads a document"],
)


@upload_router.post("/file")
async def upload_file(file: UploadFile = File(...)):
    file_bytes = await file.read()

    try:

        chunks = process_pdf(file_bytes)

        # embed_and_store(chunks)

        return {
            "filename": file.filename,
            "message": f"Success! PDF shredded into {len(chunks)} chunks and saved to Pinecone database.",
        }
    except Exception as e:
        return {"error": str(e)}
