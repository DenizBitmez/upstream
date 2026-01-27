from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_session
from app.models.models import MonitoredSite
from app.core.security import limiter

router = APIRouter(prefix="/sites", tags=["Sites"])

@router.post("/", response_model=MonitoredSite)
@limiter.limit("5/minute")
async def create_site(request: Request, site: MonitoredSite, session: AsyncSession = Depends(get_session)):
    session.add(site)
    await session.commit()
    await session.refresh(site)
    return site

@router.get("/", response_model=List[MonitoredSite])
async def read_sites(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(MonitoredSite))
    return result.scalars().all()

@router.delete("/{site_id}")
async def delete_site(site_id: int, session: AsyncSession = Depends(get_session)):
    site = await session.get(MonitoredSite, site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Site not found")
    await session.delete(site)
    await session.commit()
    return {"ok": True}
