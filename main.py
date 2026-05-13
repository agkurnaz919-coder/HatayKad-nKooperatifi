import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import product_router
from app.db.base import Base
from app.core.database import engine

# Veritabanı tablolarını oluştur
Base.metadata.create_all(bind=engine)

# FastAPI uygulaması
app = FastAPI(
    title="Market Asistanı API",
    description="Yapay Zeka Destekli Akıllı Stok ve Envanter Yönetim Sistemi",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production'da spesifik domain'lere izin ver
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router'ları dahil et
from app.routers import product_router, chatbot_router

app.include_router(product_router)
app.include_router(chatbot_router, prefix="/chatbot", tags=["Chatbot"])
@app.get("/")
def read_root():
    """
    Ana sayfa endpoint'i.
    """
    return {"message": "Market Asistanı API'ye hoş geldiniz!"}