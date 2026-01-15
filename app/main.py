from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncio
from dotenv import load_dotenv
from app.core.database import init_db

load_dotenv()

from app.services.monitor import monitor_service
from app.api.routers import sites, stats, realtime


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    await monitor_service.start()
    
    # Start the monitoring loop in background
    task = asyncio.create_task(monitor_service.run_checks())
    
    yield
    
    # Shutdown
    await monitor_service.stop()
    task.cancel()

app = FastAPI(title="UpStream API", lifespan=lifespan)

app.include_router(sites.router)
app.include_router(stats.router)
app.include_router(realtime.router)


from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def root():
    return FileResponse('app/static/index.html')
