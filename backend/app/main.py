
from fastapi import FastAPI

app = FastAPI(
    title="Attendance Management System",
    description="Backend API for managing student attendance",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Attendance Backend is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
