
from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse, HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy import text

from .config import settings
from .database import Base, engine, SessionLocal
from .routers import auth_routes

app = FastAPI(title=settings.APP_NAME)

# Create tables (demo only; in real prod use Alembic)
Base.metadata.create_all(bind=engine)

# Static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# CORS (demo permissive; restrict in real prod)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sessions (not strictly needed for JWT, but handy for flashes)
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

app.include_router(auth_routes.router)

@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    if request.cookies.get("access_token"):
        return RedirectResponse(url="/dashboard")
    return RedirectResponse(url="/login")

@app.get("/healthz")
def healthz():
    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))
        return PlainTextResponse("ok")
    except Exception as e:
        return PlainTextResponse(f"db_error: {e}", status_code=500)
