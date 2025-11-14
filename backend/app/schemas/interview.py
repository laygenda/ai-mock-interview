from pydantic import BaseModel
from typing import List

# === INPUT ===
class InterviewRequest(BaseModel):
    """
    Schema untuk data yang dikirim oleh Frontend (React)
    """
    role: str
    level: str
    user_description: str

# === OUTPUT ===
class Question(BaseModel):
    """
    Schema untuk satu pertanyaan tunggal
    """
    source: str  # Sumber (misal: "static", "dynamic-llm")
    text: str

class InterviewResponse(BaseModel):
    """
    Schema untuk data yang dikirim kembali ke Frontend (React)
    """
    generated_questions: List[Question]

    class Config:
        orm_mode = True