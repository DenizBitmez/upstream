from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class MonitoredSite(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    url: str
    interval_seconds: int = Field(default=300) # Default 5 mins
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class HealthCheckLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    site_id: int = Field(foreign_key="monitoredsite.id")
    status_code: Optional[int] = None
    latency_ms: Optional[float] = None
    is_online: bool
    error_message: Optional[str] = None
    checked_at: datetime = Field(default_factory=datetime.utcnow)
