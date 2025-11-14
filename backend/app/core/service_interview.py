from sqlalchemy.orm import Session
from app.schemas.interview import InterviewRequest, Question
from app.db.repository import get_static_questions_from_db
from app.nlp.nlp_processor import process_text
from app.llm.gemini_client import get_dynamic_questions

def process_interview(db: Session, request: InterviewRequest) -> list[Question]:
    """
    Otomatisasi alur kerja hybrid (Versi Final):
    1. Ambil soal statis dari DB.
    2. Proses teks deskripsi dengan NLP lokal.
    3. Minta soal dinamis ke LLM berdasarkan hasil NLP.
    4. Gabungkan dan kembalikan.
    """
    
    # --- Langkah 1: Ambil Soal Statis ---
    print("Langkah 1: Mengambil soal statis dari DB...")
    static_questions = get_static_questions_from_db(db, request.role, request.level)
    print(f"Ditemukan {len(static_questions)} soal statis.")
    
    # --- Langkah 2: Proses NLP (Lokal) ---
    print("Langkah 2: Memulai proses NLP...")
    nlp_result = process_text(request.user_description)
    print(f"Hasil NLP: {nlp_result.model_dump_json()}")

    # --- Langkah 3: Panggil LLM (Dinamis) ---
    print("Langkah 3: Memanggil LLM untuk pertanyaan dinamis...")
    dynamic_questions = get_dynamic_questions(request.role, request.level, nlp_result)
    print(f"Ditemukan {len(dynamic_questions)} soal dinamis.")
    
    # --- Langkah 4: Gabungkan ---
    all_questions = static_questions + dynamic_questions
    print(f"Total {len(all_questions)} pertanyaan dihasilkan.")
    
    return all_questions