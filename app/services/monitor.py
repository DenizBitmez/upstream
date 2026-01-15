import asyncio
import httpx
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
import logging
from app.core.database import get_session
from app.models.models import MonitoredSite, HealthCheckLog

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MonitorService:
    def __init__(self):
        self.client = None
        self.running = False

    async def start(self):
        self.client = httpx.AsyncClient(timeout=10.0)
        self.running = True
        logger.info("MonitorService started.")

    async def stop(self):
        self.running = False
        if self.client:
            await self.client.aclose()
        logger.info("MonitorService stopped.")

    async def check_site(self, site: MonitoredSite):
        if not self.client:
            return

        site_id = site.id
        url = site.url
        site_name = site.name
        
        start_time = datetime.now()
        error_msg = None
        status_code = None
        is_online = False

        try:
            response = await self.client.get(url)
            status_code = response.status_code
            is_online = 200 <= status_code < 400
        except httpx.TimeoutException:
            error_msg = "Timeout"
        except httpx.ConnectError:
            error_msg = "Connection Error"
        except Exception as e:
            error_msg = str(e)

        latency = (datetime.now() - start_time).total_seconds() * 1000
        
        if not is_online:
            from app.services.notifier import notifier
            alert_msg = f"🚨 **ALERT**: {site_name} is DOWN!\nURL: {url}\nError: {error_msg or status_code}"
            await notifier.send_notification(alert_msg)

        log_entry = HealthCheckLog(
            site_id=site_id,
            status_code=status_code,
            latency_ms=latency,
            is_online=is_online,
            error_message=error_msg
        )
        return log_entry

    async def run_checks(self):
        while self.running:
            try:
                async for session in get_session():
                    stmt = select(MonitoredSite).where(MonitoredSite.is_active == True)
                    result = await session.execute(stmt)
                    sites = result.scalars().all()

                    if not sites:
                        logger.info("No active sites to monitor.")
                    else:
                        tasks = [self.check_site(site) for site in sites]
                        results = await asyncio.gather(*tasks)

                        for log in results:
                            if log:
                                session.add(log)
                                # Broadcast real-time update
                                from app.services.websocket_manager import manager
                                await manager.broadcast(log.model_dump(mode='json'))
                                
                        await session.commit()
                        logger.info(f"Checked {len(sites)} sites.")
            except Exception as e:
                logger.error(f"Error in monitor loop: {e}")
            
            await asyncio.sleep(10) # Check every 10 seconds
            
monitor_service = MonitorService()
