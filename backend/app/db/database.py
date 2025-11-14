from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.config.settings import settings

# 1. Ambil URL database dari file .env via settings
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# 2. Buat "engine" untuk koneksi ke database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Buat "session factory" untuk membuat sesi database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Basis untuk model database (jika Anda ingin membuat model ORM nanti)
Base = declarative_base()

# 5. Dependency (kunci FastAPI) untuk mengelola sesi per request
def get_db():
    """
    Dependency untuk FastAPI yang menyediakan sesi database
    dan menutupnya setelah request selesai.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()