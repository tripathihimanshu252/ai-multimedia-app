✨ Key Features
Multimedia Support: Upload and process MP4, MP3, and PDF files.

AI Transcription: Uses OpenAI Whisper (via local/API) to extract text and timestamps from video/audio.

PDF Extraction: Uses pdfplumber to extract text from documents.

AI Chatbot: Integrated with Google Gemini-1.5-Flash via LangChain for intelligent Q&A based on file content.

Summarization: Automatically generates 3-point summaries for every uploaded file.

Interactive Timestamps: Clickable timestamps that sync with the video player to jump to specific topics.

🛠️ Tech Stack
Frontend: React.js, Lucide-React (Icons), Axios, React-Player.

Backend: FastAPI (Python), Uvicorn.

Database: MongoDB (NoSQL) for storing metadata, transcriptions, and summaries.

AI/ML: LangChain, Google Gemini API, OpenAI Whisper.

Infrastructure: Docker & Docker Compose (Containerization).

📥 Installation & Setup
1. Prerequisites
Python 3.10+

Node.js & npm

MongoDB (Local or Atlas)

Gemini API Key (from Google AI Studio)

2. Backend Setup
Bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
3. Frontend Setup
Bash
cd frontend
npm install
npm start
🐳 Docker Deployment
To run the entire stack (Frontend, Backend, MongoDB) using Docker:

Bash
docker-compose up --build
🧪 Testing
To run automated tests with coverage:

Bash
cd backend
pytest --cov=.
📂 Project Structure
backend/: FastAPI server, database logic, and AI processing routes.

frontend/: React components and UI logic.

storage/: Local directory for uploaded files.

docker-compose.yml: Multi-container orchestration
