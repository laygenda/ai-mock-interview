from app.schemas.nlp import NlpResult
import spacy
import re # Untuk membersihkan teks

# === Setup Model spaCy ===
# spaCy akan kita gunakan untuk tokenisasi, lemmatization, dan POS
# Jika model belum ada, script ini akan otomatis men-download-nya
try:
    nlp = spacy.load("en_core_web_sm")
    print("Model spaCy 'en_core_web_sm' berhasil dimuat.")
except OSError:
    print("Model 'en_core_web_sm' tidak ditemukan. Men-download...")
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# === A. Metode Pre-processing (Metode 1-4) ===
def preprocess_text(text: str) -> str:
    # 2. Case Folding
    text = text.lower()
    
    # Menghapus karakter non-alfanumerik sederhana (bisa Anda kembangkan)
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    # 1, 3, 4 (Tokenize, Stopword, Lemmatize) akan ditangani spaCy
    # Kita bisa membuatnya lebih eksplisit jika perlu
    
    return text

# === B. Metode Ekstraksi (Metode 5-9) ===
# Ini adalah placeholder sederhana untuk NER/Keyword Extraction Anda.
# Anda bisa mengganti ini dengan model NER kustom/TF-IDF Anda.

# Corpus sederhana (Metode 10)
KNOWN_SKILLS = ["python", "sql", "machine learning", "pandas", "numpy", "scikit-learn", "data visualization"]
KNOWN_TOOLS = ["tableau", "powerbi", "power bi", "airflow", "docker", "git", "shopee", "excel"]
KNOWN_CONCEPTS = ["churn rate", "analisis churn", "a/b testing", "etl", "data warehouse", "deteksi anomali"]

def simple_extraction(text: str) -> NlpResult:
    """
    Placeholder untuk Metode 6 (NER) & 8 (Keyword Extraction).
    Menggunakan pencocokan kata kunci sederhana.
    """
    found_skills = {skill for skill in KNOWN_SKILLS if skill in text}
    found_tools = {tool for tool in KNOWN_TOOLS if tool in text}
    found_concepts = {concept for concept in KNOWN_CONCEPTS if concept in text}
    
    # Contoh N-gram sederhana (Metode 7) menggunakan spaCy
    doc = nlp(text)
    for chunk in doc.noun_chunks:
        if len(chunk.text.split()) > 1: # Cari frasa (bukan 1 kata)
            found_concepts.add(chunk.text)
            
    return NlpResult(
        skills=list(found_skills),
        tools=list(found_tools),
        key_concepts=list(found_concepts)
    )

# === Fungsi Utama ===
def process_text(text: str) -> NlpResult:
    """
    Fungsi 'otak' NLP yang menjalankan seluruh pipeline.
    """
    # 1. Preprocessing
    cleaned_text = preprocess_text(text)
    
    # 2. Ekstraksi (Tempat 12 metode Anda diterapkan)
    nlp_results = simple_extraction(cleaned_text)
    
    return nlp_results