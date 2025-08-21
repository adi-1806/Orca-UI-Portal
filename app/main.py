from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.core.settings import settings
from app.api.v1.router import api_router
from app.api.v1 import auth
from app.api.v1 import admin

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    app.mount("/static", StaticFiles(directory="static"), name="static")

    templates = Jinja2Templates(directory="templates")

    @app.get("/home.html", response_class=HTMLResponse)
    async def home_page(request: Request):
        return templates.TemplateResponse("home.html", {"request": request})

    @app.get("/login", response_class=HTMLResponse)
    async def login_page(request: Request):
        return templates.TemplateResponse("login.html", {"request": request})

    @app.get("/signup", response_class=HTMLResponse)
    async def signup_page(request: Request):
        return templates.TemplateResponse("signup.html", {"request": request})

    @app.get("/admin", response_class=HTMLResponse)
    async def admin_page(request: Request):
        #TODO: Add proper authentication/role check for admin
        return templates.TemplateResponse("adminDashboard.html", {"request": request})

    app.include_router(api_router, prefix=settings.API_PREFIX)
    app.include_router(auth.router)
    app.include_router(admin.router, prefix="/api/v1/auth/admin", tags=["admin"])
    return app

app = create_app()
