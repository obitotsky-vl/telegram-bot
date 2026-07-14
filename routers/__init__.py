from aiogram import Router
from handlers.common import router as common_router
from handlers.client import router as client_router
from handlers.admin import router as admin_router

def setup_routers() -> Router:
    main_router = Router()
    main_router.include_router(common_router)
    main_router.include_router(client_router)
    main_router.include_router(admin_router)
    return main_router