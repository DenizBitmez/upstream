from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncio
from dotenv import load_dotenv
from app.core.database import init_db
from app.core.security import limiter
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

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

# Security Middleware
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, this should be specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["*"] # In production, this should be specific hosts
)

app.include_router(sites.router)
app.include_router(stats.router)
app.include_router(realtime.router)


from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def root():
    return FileResponse('app/static/index.html')
