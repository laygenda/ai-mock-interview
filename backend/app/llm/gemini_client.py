import httpx
import json
import re
from app.config.settings import settings
from app.schemas.nlp import NlpResult
from app.schemas.interview import Question


# =====================================================
# CLEANER — FIX MASALAH OUTPUT GEMINI ( TRIPLE BACKTICK )
# =====================================================
def clean_llm_json(text: str) -> str:
    """
    Membersihkan output Gemini agar menjadi JSON valid.
    Menghapus:
    - ```json
    - ```
    - karakter tak penting
    Kemudian mengekstrak array JSON pertama.
    """
    if not isinstance(text, str):
        raise ValueError("LLM response bukan string.")

    # 1. Hapus blok ```json ... ```
    text = text.replace("```json", "").replace("```", "").strip()

    # 2. Cari JSON array pertama:  ["q1", "q2", ...]
    array_match = re.search(r"\[[\s\S]*\]", text)
    if array_match:
        return array_match.group(0).strip()

    # fallback: mungkin Gemini sudah memberi array bersih
    return text.strip()


# =====================================================
# FUNCTION UTAMA — MEMINTA PERTANYAAN DARI GEMINI
# =====================================================
def get_dynamic_questions(role: str, level: str, nlp_result: NlpResult) -> list[Question]:

    nlp_json = nlp_result.model_dump_json(exclude={"main_topic", "topic_score"})

    prompt = f"""
    Anda adalah seorang senior {role} Manager yang sedang merekrut.
    Saya memiliki seorang kandidat {level}. 

    Saya sudah melakukan analisis NLP pada deskripsi dirinya dan menemukan informasi terstruktur berikut:
    {nlp_json}

    Analisis kemiripan menemukan Topik Utama kandidat:
    {nlp_result.main_topic} (skor {nlp_result.topic_score:.2f})

    Tugas:
    Buatkan 2 pertanyaan wawancara teknis mendalam.

    Aturan wajib:
    1. Pertanyaan 1 harus fokus pada topik '{nlp_result.main_topic}'.
    2. Pertanyaan 2 harus menghubungkan salah satu tools/skills dengan key_concepts.
    3. Level kesulitan: {level}.
    4. Format output: JSON array, contoh ["q1", "q2"].
    """

    print("\n=== PROMPT FINAL KE GEMINI ===")
    print(prompt)
    print("==============================\n")

    # MODEL TERBAIK UNTUK GENERATE KONTEN
    MODEL_NAME = "models/gemini-2.5-flash"

    API_URL = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"{MODEL_NAME}:generateContent?key={settings.GEMINI_API_KEY}"
    )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        with httpx.Client(timeout=60.0) as client:
            response = client.post(API_URL, json=payload)
            response.raise_for_status()

        response_json = response.json()
        raw_text = response_json["candidates"][0]["content"]["parts"][0]["text"]

        print("=== RAW RESPONSE DARI GEMINI ===")
        print(raw_text)
        print("================================\n")

        # ===========================
        # FIX: BERSIHKAN OUTPUT GEMINI
        # ===========================
        cleaned = clean_llm_json(raw_text)

        print("=== CLEANED JSON ===")
        print(cleaned)
        print("====================\n")

        # PARSE KE PYTHON LIST
        question_list = json.loads(cleaned)

        # RETURN FORMAT SESUAI SCHEMA
        return [
            Question(source="dynamic-llm", text=q)
            for q in question_list
        ]

    except httpx.HTTPStatusError as http_err:
        print("[HTTP ERROR]", http_err.response.text)
        return [Question(source="dynamic-llm-http-error", text=f"HTTP Error {http_err.response.status_code}")]

    except Exception as e:
        print("[EXCEPTION] Parsing gagal:", e)
        return [Question(source="dynamic-llm-error", text="Maaf, terjadi error saat generate pertanyaan dinamis.")]