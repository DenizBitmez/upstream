from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

from pydantic import validator
    
class MonitoredSite(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, max_length=100)
    url: str = Field(max_length=2048)
    interval_seconds: int = Field(default=300) # Default 5 mins
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    @validator("interval_seconds")
    def interval_must_be_sufficient(cls, v):
        if v < 30:
            raise ValueError("Interval must be at least 30 seconds")
        return v

    @validator("url")
    def url_must_be_http(cls, v):
        if not (v.startswith("http://") or v.startswith("https://")):
            raise ValueError("URL must start with http:// or https://")
        return v

class HealthCheckLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    site_id: int = Field(foreign_key="monitoredsite.id")
    status_code: Optional[int] = None
    latency_ms: Optional[float] = None
    is_online: bool
    error_message: Optional[str] = None
    checked_at: datetime = Field(default_factory=datetime.utcnow)
