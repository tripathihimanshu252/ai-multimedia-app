from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import routes.uploads as uploads  # 'backend.' hata diya
from pydantic import BaseModel
from bson import ObjectId
from database import files_collection # 'backend.' hata diya

app = FastAPI()

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router include karein
app.include_router(uploads.router)

class ChatRequest(BaseModel):
    file_id: str
    question: str

@app.post("/api/chat")
async def chat_with_file(req: ChatRequest):
    file_data = await files_collection.find_one({"_id": ObjectId(req.file_id)})
    if not file_data:
        return {"error": "File context not found"}
        
    context = file_data.get("transcription", "")
    
    # LangChain Gemini Logic
    from routes.uploads import llm 
    prompt = (
        f"You are an AI assistant. Use the context below to answer the user's question.\n"
        f"Context: {context[:5000]}\n\n"
        f"Question: {req.question}\n"
        f"Answer:"
    )
    
    response = llm.invoke(prompt)
    return {"answer": response.content}

@app.get("/")
async def root():
    return {"message": "AI Multimedia Backend is Running!"}