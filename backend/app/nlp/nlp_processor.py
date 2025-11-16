from app.schemas.nlp import NlpResult
from .a_preprocessing import run_preprocessing
from .b_feature_extraction import extract_manual_keywords, extract_auto_keywords
from .b_ner import extract_entities
from .c_modelling import find_main_topic, find_secondary_topics

def process_text(text: str) -> NlpResult:
    """
    Fungsi 'otak' (Orchestrator) yang menjalankan seluruh pipeline
    dengan memanggil modul-modul terpisah.
    """
    
    print("Memulai pipeline NLP (Refactored)...")
    
    # --- A. Pre-processing ---
    text_stopped, text_stemmed = run_preprocessing(text)
    print(f"Teks Stemmed: {text_stemmed}")

    # --- B. Ekstraksi Fitur ---
    skills, tools, concepts = extract_manual_keywords(text_stemmed)
    auto_concepts = extract_auto_keywords(text_stemmed)
    org_entities = extract_entities(text.lower())
    
    # --- C. Analisis Topik ---
    # 1. Topic Modelling (Sentence-Transformers - Metode 11)
    main_topic, topic_score = find_main_topic(text_stopped)
    print(f"Topik Utama Ditemukan: '{main_topic}' (Skor: {topic_score:.4f})")
    
    # === TAMBAHKAN BLOK INI ===
    # 2. Topic Modeling (LDA - Metode 12)
    # Kita gunakan teks yang sudah di-stem untuk LDA
    secondary_topics = find_secondary_topics(text_stemmed)
    # === AKHIR BLOK BARU ===

    # --- D. Finalisasi Hasil ---
    final_tools = tools.union(org_entities) 
    final_concepts = concepts.union(auto_concepts)
    
    # Hapus keyword yang tumpang tindih
    final_concepts = final_concepts - final_tools - skills

    result = NlpResult(
        skills=list(skills),
        tools=list(final_tools),
        key_concepts=list(final_concepts),
        main_topic=main_topic,
        topic_score=topic_score,
        secondary_topics=secondary_topics # <-- Tambahkan hasil baru
    )
    
    print(f"Hasil NLP Final: {result.model_dump_json()}")
    return result