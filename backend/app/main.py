from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import router_interview

# Inisialisasi aplikasi FastAPI
app = FastAPI(
    title="AI Mock Interview API",
    description="API untuk menghasilkan pertanyaan wawancara menggunakan NLP dan LLM",
    version="1.0.0"
)

# === Konfigurasi CORS ===
# Ini SANGAT PENTING agar React (di port 3000) bisa
# mengakses API ini (di port 8000)
origins = [
    "http://localhost:3000",  # Alamat React (frontend)
    "http://localhost",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Izinkan semua method (GET, POST, dll)
    allow_headers=["*"],  # Izinkan semua header
)


# === Memasang Router ===
# Semua endpoint dari router_interview akan memiliki prefix /api/v1
app.include_router(router_interview.router, prefix="/api/v1", tags=["Interview"])


# === Root Endpoint (untuk tes) ===
@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Selamat datang di AI Mock Interview API"}