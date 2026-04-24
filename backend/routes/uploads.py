from fastapi import APIRouter, UploadFile, File, BackgroundTasks
import os, shutil, datetime, pdfplumber
from bson import ObjectId
from langchain_google_genai import ChatGoogleGenerativeAI
from database import files_collection
from utils.transcriber import transcribe_media

router = APIRouter(prefix="/api")
os.makedirs("storage", exist_ok=True)

# Aapki Gemini Key maine yahan add kar di hai
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash", 
    google_api_key="AIzaSyDiNG6aeJ_nQN1FH0FPSQgXUMbdor3AJMs"
)

async def run_ai_processing(file_id, file_path, is_pdf):
    try:
        text_content = ""
        segments = []
        
        if is_pdf:
            # PDF se text nikalna
            with pdfplumber.open(file_path) as pdf:
                text_content = "\n".join([page.extract_text() for page in pdf.pages if page.extract_text()])
        else:
            # Video se transcription nikalna
            data = transcribe_media(file_path)
            text_content = data['text']
            segments = data['segments']

        # Summarization: AI se summary mangwana
        summary_prompt = f"Summarize the following content in 3 short bullet points:\n\n{text_content[:4000]}"
        summary_res = llm.invoke(summary_prompt)
        summary = summary_res.content

        # MongoDB update
        await files_collection.update_one(
            {"_id": ObjectId(file_id)}, 
            {"$set": {
                "transcription": text_content,
                "summary": summary,
                "segments": segments,
                "status": "completed"
            }}
        )
        print(f"✅ AI Processing (PDF/Video) finished for {file_id}")
    except Exception as e:
        print(f"❌ Error during AI processing: {e}")

@router.post("/upload")
async def upload_file(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    file_path = os.path.join("storage", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    is_pdf = file.filename.endswith('.pdf')
    
    new_file = await files_collection.insert_one({
        "filename": file.filename,
        "status": "processing",
        "upload_date": datetime.datetime.utcnow(),
        "type": "pdf" if is_pdf else "video"
    })
    
    file_id = str(new_file.inserted_id)
    background_tasks.add_task(run_ai_processing, file_id, file_path, is_pdf)
    return {"id": file_id}

@router.get("/status/{file_id}")
async def get_status(file_id: str):
    file = await files_collection.find_one({"_id": ObjectId(file_id)})
    if file:
        return {
            "status": file.get("status"),
            "transcription": file.get("transcription", ""),
            "summary": file.get("summary", ""),
            "segments": file.get("segments", []),
            "type": file.get("type")
        }
    return {"error": "Not found"}