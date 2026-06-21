"""
NutriFridge AI — FastAPI Application Entry Point

This file bootstraps the FastAPI application, registers all route routers,
configures CORS middleware, and sets up the application lifecycle (startup/shutdown).
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config.settings import settings
from app.api.endpoints import (
    auth,
    profile,
    fridge,
    ingredients,
    meal_generator,
    calorie_tracker,
    meal_planner,
    dashboard,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: startup and shutdown events."""
    # Startup: initialize DB connection pool, Redis, etc.
    from app.core.config.database import init_db
    await init_db()
    yield
    # Shutdown: close connections
    from app.core.config.database import close_db
    await close_db()


def create_application() -> FastAPI:
    """Factory function that creates and configures the FastAPI app."""
    app = FastAPI(
        title="NutriFridge AI",
        description="AI-powered fridge scanner and meal planner API",
        version="1.0.0",
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
        lifespan=lifespan,
    )

    # CORS — allow mobile app to connect
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register API routers with /api/v1 prefix
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
    app.include_router(profile.router, prefix="/api/v1/profile", tags=["Profile"])
    app.include_router(fridge.router, prefix="/api/v1/fridge", tags=["Fridge"])
    app.include_router(ingredients.router, prefix="/api/v1/ingredients", tags=["Ingredients"])
    app.include_router(meal_generator.router, prefix="/api/v1/meals", tags=["Meal Generator"])
    app.include_router(calorie_tracker.router, prefix="/api/v1/tracker", tags=["Calorie Tracker"])
    app.include_router(meal_planner.router, prefix="/api/v1/planner", tags=["Meal Planner"])
    app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])

    @health get("/health", tags=["Health"])
    async def health_check():
        return {"status": "healthy", "app": "NutriFridge AI"}

    return app


app = create_application()