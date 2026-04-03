from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pipeline import Pipeline
import shutil
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pipeline = Pipeline()

os.makedirs("data", exist_ok=True)

class FileRequest(BaseModel):
    file_path: str

class QueryRequest(BaseModel):
    query: str
    n_results: int = 3

@app.get("/health")
def health():
    return {"status": "Backend running"}

@app.post("/upload-file")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join("data", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    result = pipeline.add_file(file_path)
    return {"message": result, "file_path": file_path}

@app.post("/add-file")
def add_file(request: FileRequest):
    result = pipeline.add_file(request.file_path)
    return {"message": result}

@app.delete("/remove-file")
def remove_file(request: FileRequest):
    result = pipeline.remove_file(request.file_path)
    return {"message": result}

@app.post("/query")
def query_documents(request: QueryRequest):
    results = pipeline.query(request.query, request.n_results)
    return {"results": results}

@app.get("/list-files")
def list_files():
    return {"files": pipeline.list_files()}