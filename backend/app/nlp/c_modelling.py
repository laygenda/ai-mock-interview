from . import similarity_model # Impor dari __init__.py di folder ini
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import Tuple, Optional, List
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

# Corpus Baru (Metode 10 - Kontekstual)
JOB_PILLARS = {
    "Analisis & Visualisasi Data": "Analisis data, visualisasi, membuat dashboard, reporting, wawasan bisnis, tableau, power bi, excel, analisis uang",
    "Rekayasa Data (ETL)": "Rekayasa data, pipeline, ETL, aliran data, data warehouse, data lake, airflow, sql, realtime",
    "Machine Learning & AI": "Machine learning, model statistik, kecerdasan buatan, python, scikit-learn, prediksi, forecasting, sentimen, klaster, clustering",
    "Eksperimen & Statistik": "Statistik, A/B testing, uji hipotesis, analisis statistik, churn rate, p-value"
}
PILLAR_NAMES = list(JOB_PILLARS.keys())
PILLAR_DESCRIPTIONS = list(JOB_PILLARS.values())

# Pre-compute embeddings (dihitung sekali saat server start)
if similarity_model:
    pillar_embeddings = similarity_model.encode(PILLAR_DESCRIPTIONS)
else:
    pillar_embeddings = None

def find_main_topic(text_stopped: str) -> Tuple[Optional[str], float]:
    """
    Implementasi Metode 11 (Text Similarity).
    Mencari topik utama dari deskripsi user.
    """
    top_pillar_name = None
    top_pillar_score = 0.0

    if similarity_model and pillar_embeddings is not None:
        # Ubah deskripsi user menjadi vektor
        user_embedding = similarity_model.encode([text_stopped])
        
        # Bandingkan vektor user dengan vektor pilar
        sim_scores = cosine_similarity(user_embedding, pillar_embeddings)
        
        # Ambil skor tertinggi
        top_pillar_index = np.argmax(sim_scores)
        top_pillar_score = sim_scores[0, top_pillar_index]
        top_pillar_name = PILLAR_NAMES[top_pillar_index]
    
    return top_pillar_name, float(top_pillar_score)

def find_secondary_topics(text_stemmed: str) -> List[str]:
    """
    Implementasi Metode 12 (Topic Modeling - LDA)
    Mencari topik-topik sekunder (unsupervised).
    """
    print("Memulai Metode 12 (LDA) untuk topik sekunder...")
    
    secondary_topics = []
    
    try:
        # Kita butuh lebih dari 1 kata untuk LDA
        if len(text_stemmed.split()) < 3:
            print("LDA dilewati: Teks terlalu pendek.")
            return []

        # 1. Vektorisasi Teks (Ubah kata jadi angka)
        # Kita gunakan CountVectorizer untuk LDA
        vectorizer = CountVectorizer(max_features=10, max_df=1.0, min_df=1)
        
        X = vectorizer.fit_transform([text_stemmed])
        
        # 2. Terapkan LDA
        # Kita cari 2 topik tersembunyi
        lda = LatentDirichletAllocation(n_components=2, random_state=42)
        lda.fit(X)
        
        # 3. Ambil kata-kata kunci dari setiap topik
        feature_names = vectorizer.get_feature_names_out()
        
        for topic_idx, topic in enumerate(lda.components_):
            # Ambil 2 kata teratas dari topik ini
            top_words_indices = topic.argsort()[:-3:-1] # Ambil top 2
            top_words = [feature_names[i] for i in top_words_indices]
            
            # Gabungkan menjadi satu string topik
            topic_str = " ".join(top_words)
            secondary_topics.append(topic_str)
            print(f"LDA Topik Sekunder {topic_idx + 1}: {topic_str}")

        return secondary_topics
        
    except Exception as e:
        print(f"Error saat menjalankan LDA: {e}")
        return []