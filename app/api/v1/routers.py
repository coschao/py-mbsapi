from fastapi import APIRouter
from app.api.v1.endpoints import ombmm, token, sys

api_router = APIRouter()

api_router.include_router(ombmm.router, prefix="/OMB/MM", tags=["ombmm"])
api_router.include_router(token.router, prefix="/OMB/v1", tags=["token"])
api_router.include_router(sys.router, prefix="/api/sys", tags=["sys"])
