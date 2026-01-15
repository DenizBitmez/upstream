from fastapi import APIRouter, Depends
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_session
from app.models.models import HealthCheckLog, MonitoredSite

router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/latest", response_model=List[HealthCheckLog])
async def get_latest_stats(session: AsyncSession = Depends(get_session)):
    # Simple query to get last 50 logs
    stmt = select(HealthCheckLog).order_by(HealthCheckLog.checked_at.desc()).limit(50)
    result = await session.execute(stmt)
    return result.scalars().all()
