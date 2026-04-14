from fastapi import APIRouter

from backend.api.endpoints import user_router, base_router


main_router = APIRouter()


main_router.include_router(user_router)
main_router.include_router(
    base_router,
    prefix='/test',
    tags=['Базовые возможности FasAPI']
)
