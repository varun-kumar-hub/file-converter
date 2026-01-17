import os
import shutil
import uuid
from typing import List, Optional

from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from utils.detect_type import detect_file_type, get_valid_outputs, GlobalSupportedFormats
from utils.cleanup import schedule_cleanup

app = FastAPI(title="File Converter Local")

# CORS Configuration
origins = [
    "http://localhost:5173",  # Vite default
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directories
UPLOAD_DIR = "temp/uploads"
OUTPUT_DIR = "temp/outputs"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

class UploadResponse(BaseModel):
    file_id: str
    filename: str
    size: int
    detected_type: str
    valid_outputs: List[str]

class ConversionRequest(BaseModel):
    file_id: str
    target_format: str

@app.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    try:
        file_id = str(uuid.uuid4())
        ext = os.path.splitext(file.filename)[1].lower()
        if not ext:
            # Try to guess or just append nothing (detect_type handles it?)
            # For now, let's keep original extension or blank
            pass
        
        safe_filename = f"{file_id}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, safe_filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        file_size = os.path.getsize(file_path)
        
        # Detect type
        category, detected_format = detect_file_type(file.filename)
        
        # Get valid outputs
        valid_outputs = get_valid_outputs(category, detected_format)
        
        return {
            "file_id": file_id,
            "filename": file.filename,
            "size": file_size,
            "detected_type": f"{category} ({detected_format})",
            "valid_outputs": valid_outputs
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/convert")
async def convert_file(request: ConversionRequest, background_tasks: BackgroundTasks):
    from converters.manager import convert_file_task
    
    # Check if file exists (we need to find it by ID)
    # Since we prepended ID to filename, we need to search or store mapping.
    # Simpler: find file starting with file_id in UPLOAD_DIR
    files = os.listdir(UPLOAD_DIR)
    target_file = next((f for f in files if f.startswith(request.file_id)), None)
    
    if not target_file:
        raise HTTPException(status_code=404, detail="File not found")
        
    input_path = os.path.join(UPLOAD_DIR, target_file)
    output_filename = f"{request.file_id}_converted.{request.target_format.lower()}"
    output_path = os.path.join(OUTPUT_DIR, output_filename)
    
    try:
        # Perform conversion
        # We'll run this synchronously for now or via a helper if it takes time. 
        # For progress updates, websockets are better, but for v1 simple POST is okay.
        output_result_path = await convert_file_task(input_path, output_path, request.target_format)
        
        if not os.path.exists(output_result_path):
             raise HTTPException(status_code=500, detail="Conversion failed to produce output")
             
        # Schedule cleanup
        background_tasks.add_task(schedule_cleanup, input_path)
        # background_tasks.add_task(schedule_cleanup, output_result_path, delay=3600) # Keep output for a while
        
        return {"file_id": request.file_id, "download_url": f"/download/{os.path.basename(output_result_path)}"}
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Conversion error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(OUTPUT_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, filename=filename)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
