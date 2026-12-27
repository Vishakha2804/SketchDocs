from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from database import engine, Base
from .auth import router as auth_router
from .ws import router as ws_router

import os


# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI()

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth_router, prefix="/auth")
app.include_router(ws_router, prefix="/ws")


@app.get("/")
def read_root():
    return {"message": "Welcome to SketchDocs API"}
