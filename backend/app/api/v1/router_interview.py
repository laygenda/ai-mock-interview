from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.interview import InterviewRequest, InterviewResponse
from app.core.service_interview import process_interview

router = APIRouter()

@router.post("/generate_questions", response_model=InterviewResponse)
def generate_questions(
    request: InterviewRequest, 
    db: Session = Depends(get_db)
):
    """
    Endpoint utama untuk menghasilkan pertanyaan wawancara.
    """
    try:
        # 1. Menerima data JSON (divalidasi oleh InterviewRequest)
        # 2. Mendapatkan sesi DB (disediakan oleh Depends(get_db))
        
        # 3. Melempar semua logika ke "service" (Prinsip Clean Code)
        questions = process_interview(db, request)
        
        # 4. Mengembalikan hasil (divalidasi oleh InterviewResponse)
        return InterviewResponse(generated_questions=questions)
        
    except Exception as e:
        # Menangani jika ada error
        print(f"Terjadi error: {e}")
        raise HTTPException(status_code=500, detail=str(e))