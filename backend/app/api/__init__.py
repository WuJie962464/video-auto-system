from fastapi import APIRouter
from app.api import auth, users, tasks, resources, video, ai, compilation, tiktok, analytics

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
router.include_router(resources.router, prefix="/resources", tags=["resources"])
router.include_router(video.router, prefix="/video", tags=["video"])
router.include_router(ai.router, prefix="/ai", tags=["ai"])
router.include_router(compilation.router, prefix="/compilations", tags=["compilations"])
router.include_router(tiktok.router, prefix="/tiktok", tags=["tiktok"])
router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
