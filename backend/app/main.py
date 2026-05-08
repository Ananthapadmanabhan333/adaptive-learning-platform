from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import tutor

app = FastAPI(title="Adaptive Learning Platform API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tutor.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Adaptive Learning Platform API"}
