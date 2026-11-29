
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

from app.api.food import router as food_router
from app.api.nutrition import router as nutrition_router
from app.api.ingredients import router as ingredients_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register API routers
app.include_router(food_router)
app.include_router(nutrition_router)
app.include_router(ingredients_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to NUTRISCAN AI",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NUTRISCAN AI",
        "ai_engine": "Food recognition configured",
        "nutrition_engine": "Ready",
        "ingredient_engine": "Ready"
    }


@app.get("/api/v1/dashboard/stats")
def dashboard_stats():
    return {
        "food_scanned": 0,
        "meals_analyzed": 0,
        "average_calories": 0,
        "nutrition_score": 0
    }
