import os
import secrets
from fastapi import APIRouter, Request, Depends, HTTPException, status
from fastapi.templating import Jinja2Templates
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from app.services.supabase_service import supabase_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")
security = HTTPBasic()

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = os.environ.get("ADMIN_USERNAME", "admin")
    correct_password = os.environ.get("ADMIN_PASSWORD", "password123")
    
    is_correct_username = secrets.compare_digest(credentials.username, correct_username)
    is_correct_password = secrets.compare_digest(credentials.password, correct_password)
    
    if not (is_correct_username and is_correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

@router.get("/")
async def index_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/admin")
async def admin_page(request: Request, username: str = Depends(authenticate)):
    try:
        latest = supabase_service.get_latest()
        history = supabase_service.get_numbers(limit=20)
        return templates.TemplateResponse("admin.html", {
            "request": request, 
            "latest": latest, 
            "history": history,
            "username": username
        })
    except Exception as e:
        # 即使 Supabase 暫時無法連接，也讓頁面能載入，後續靠輪詢更新
        return templates.TemplateResponse("admin.html", {
            "request": request, 
            "latest": None, 
            "history": [],
            "username": username,
            "error": str(e)
        })
