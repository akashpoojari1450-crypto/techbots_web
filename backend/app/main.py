
from fastapi import FastAPI

from app.routers.auth import router as auth_router


app = FastAPI(
    title="TechBots Club Management System",
    description="Backend API for managing TechBots club operations",
    version="1.0.0"
)


# Authentication routes
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "TechBots Backend is running successfully!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
