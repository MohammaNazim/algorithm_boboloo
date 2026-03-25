from fastapi import APIRouter

from .analytics_routes import router as analytics_router

router.include_router(analytics_router)