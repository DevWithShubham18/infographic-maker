from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn


from document_processor import process_pdf, embed_and_store

app = FastAPI(title="Report Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_bytes = await file.read()
    
    try:
       
        chunks = process_pdf(file_bytes)
        
      
        embed_and_store(chunks)
        
        return {
            "filename": file.filename, 
            "message": f"Success! PDF shredded into {len(chunks)} chunks and saved to Pinecone database."
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)