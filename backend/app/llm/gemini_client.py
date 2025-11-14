import google.generativeai as genai
from app.config.settings import settings
from app.schemas.nlp import NlpResult
from app.schemas.interview import Question
import json

# Konfigurasi API Key dari file .env
genai.configure(api_key=settings.GEMINI_API_KEY)

def get_dynamic_questions(role: str, level: str, nlp_result: NlpResult) -> list[Question]:
    """
    Menghasilkan pertanyaan dinamis menggunakan Google Gemini API
    berdasarkan hasil NLP yang terstruktur.
    """
    
    # 1. Konversi hasil NLP (Pydantic model) ke format string/JSON
    # Kita gunakan .model_dump_json() dari Pydantic
    nlp_data_json = nlp_result.model_dump_json()

    # 2. Buat Prompt (Hybrid Workflow)
    prompt = f"""
    Anda adalah seorang senior {role} Manager yang sedang merekrut.
    Saya memiliki seorang kandidat {level}. Saya sudah melakukan analisis NLP pada deskripsi dirinya dan menemukan informasi terstruktur berikut:
    {nlp_data_json}

    Tugas Anda:
    Berdasarkan HANYA pada data terstruktur yang saya berikan di atas, buatkan 2 pertanyaan wawancara teknis yang mendalam dan spesifik.

    Aturan:
    1. Hubungkan beberapa konsep jika memungkinkan.
    2. Pertanyaan harus relevan dengan data yang diberikan. Jika 'skills' kosong, jangan sebut skill.
    3. Jawab HANYA dalam format JSON list string.
    4. Format JSON harus berupa daftar string, contoh: ["pertanyaan 1", "pertanyaan 2"]
    5. Jangan tambahkan teks pembuka atau penutup apa pun seperti '```json' atau '```'.
    """

    print("--- Mengirim Prompt ke Gemini ---")
    print(prompt)
    print("---------------------------------")

    try:
        # 3. Panggil API
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        
        # 4. Bersihkan dan Parsing Respons JSON
        raw_response_text = response.text.strip()
        print(f"Respon mentah dari Gemini: {raw_response_text}")
        
        # Parsing JSON
        question_list = json.loads(raw_response_text)
        
        # 5. Konversi ke format schema 'Question'
        dynamic_questions = [
            Question(source="dynamic-llm", text=q) for q in question_list
        ]
        
        return dynamic_questions

    except Exception as e:
        print(f"Error saat memanggil atau parsing Gemini API: {e}")
        # Fallback: Jika API gagal, kembalikan pertanyaan tiruan
        return [
            Question(source="dynamic-llm-error", text="Maaf, terjadi error saat generate pertanyaan dinamis.")
        ]