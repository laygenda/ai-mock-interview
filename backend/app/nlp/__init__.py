import stanza
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from sentence_transformers import SentenceTransformer

print("--- MEMUAT MODEL-MODEL NLP (SATU KALI) ---")

# 1. Setup Stanza (Metode 1, 5)
print("Memuat model Stanza (id_sada)...")
try:
    # Kita tidak perlu stanza.download() lagi karena sudah diunduh manual
    nlp_stanza = stanza.Pipeline('id', processors='tokenize,pos')
    print("Model Stanza (tokenize, pos) berhasil dimuat.")
except Exception as e:
    print(f"Error memuat Stanza: {e}. POS Tagging akan dinonaktifkan.")
    nlp_stanza = None

# 2. Setup Sastrawi (Metode 3, 4)
stemmer = StemmerFactory().create_stemmer()
stopword_remover = StopWordRemoverFactory().create_stop_word_remover()
print("Model Sastrawi (Stemmer, Stopword) berhasil dimuat.")

# 3. Setup Sentence-Transformers (Metode 11)
try:
    similarity_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
    print("Model Sentence-Transformer (Metode 11) berhasil dimuat.")
except Exception as e:
    print(f"Error memuat SentenceTransformer: {e}. Analisis Topik akan dinonaktifkan.")
    similarity_model = None

print("--- SEMUA MODEL NLP SELESAI DIMUAT ---")