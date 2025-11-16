from pydantic import BaseModel
from typing import List, Optional

class NlpResult(BaseModel):
    """
    Schema untuk output terstruktur dari modul NLP.
    Ini akan menjadi input untuk API LLM.
    """
    skills: List[str]
    tools: List[str]
    key_concepts: List[str]
    
    main_topic: Optional[str] = None
    topic_score: Optional[float] = None
    
    # === TAMBAHKAN BARIS INI ===
    secondary_topics: List[str] = [] # Daftar topik sekunder dari LDA