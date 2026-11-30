from fastapi import APIRouter
from app.services.dashboard_service import DashboardService
from app.schemas.base_response import BASE_RESPONSES
router = APIRouter()


responses= BASE_RESPONSES

@router.get("")
async def dashboard():
    return await DashboardService.get()


