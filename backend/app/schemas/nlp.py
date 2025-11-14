from pydantic import BaseModel
from typing import List

class NlpResult(BaseModel):
    """
    Schema untuk output terstruktur dari modul NLP.
    Ini akan menjadi input untuk API LLM.
    """
    skills: List[str]
    tools: List[str]
    key_concepts: List[str]