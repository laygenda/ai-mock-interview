from sqlalchemy.orm import Session
from sqlalchemy.sql import text # Penting untuk raw SQL yang aman
from app.schemas.interview import Question

def get_static_questions_from_db(db: Session, role: str, level: str) -> list[Question]:
    """
    Mengambil pertanyaan statis dari database 'bank_soal'
    menggunakan query SQL yang aman dan mengambil 2 data acak.
    """
    print(f"Mengambil soal statis dari DB untuk: {role} - {level}")
    
    # Buat query SQL mentah dengan parameter (:role, :level)
    # Ini adalah cara aman untuk menghindari SQL Injection
    # Kita tambahkan "ORDER BY RANDOM() LIMIT 2" untuk mengambil 2 soal acak
    query = text(
        "SELECT question_text FROM bank_soal "
        "WHERE role = :role AND level = :level "
        "ORDER BY RANDOM() LIMIT 2"
    )
    
    try:
        # Eksekusi query dengan parameter
        result = db.execute(query, {"role": role, "level": level})
        
        # Ambil semua hasil
        question_rows = result.fetchall()
        
        # Konversi hasil (berupa tuple, misal: ('Apa itu SQL?',) ) ke list of Question
        static_questions = [
            Question(source="static-db", text=row[0]) for row in question_rows
        ]
        
        if not static_questions:
            print("Tidak ada soal statis ditemukan, mengembalikan fallback.")
            return [Question(source="static-db-fallback", text="Tidak ada soal statis di DB untuk kombinasi ini.")]
        
        return static_questions

    except Exception as e:
        print(f"Error saat query database: {e}")
        return [Question(source="static-db-error", text="Error saat mengambil soal dari database.")]