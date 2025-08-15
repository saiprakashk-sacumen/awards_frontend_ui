
from fastapi import APIRouter, Depends, Form, Request, status, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..models import User
from ..auth import get_password_hash, verify_password, create_access_token
from ..deps import get_current_user

templates = Jinja2Templates(directory="app/templates")
router = APIRouter()

@router.get("/register", response_class=HTMLResponse)
def register_form(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.post("/register")
def register_user(
    request: Request,
    name: str = Form(...),
    emailid: str = Form(...),
    password: str = Form(...),
    role: Optional[str] = Form("user"),
    db: Session = Depends(get_db),
):
    existing = db.query(User).filter(User.emailid == emailid).first()
    if existing:
        return templates.TemplateResponse("register.html", {"request": request, "error": "Email already registered", "name": name, "emailid": emailid, "role": role}, status_code=400)
    user = User(
        name=name,
        emailid=emailid,
        password_hash=get_password_hash(password),
        role=role or "user",
    )
    db.add(user)
    db.commit()
    return RedirectResponse(url="/login?registered=1", status_code=status.HTTP_302_FOUND)

@router.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "registered": request.query_params.get("registered")})

@router.post("/login")
def login_post(response: Response, request: Request, emailid: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.emailid == emailid).first()
    if not user or not verify_password(password, user.password_hash):
        return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid credentials", "emailid": emailid}, status_code=400)
    token = create_access_token(subject=user.emailid, additional_claims={"role": user.role})
    response = RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        secure=False,
        max_age=60*60*24,
    )
    return response

@router.get("/logout")
def logout():
    resp = RedirectResponse(url="/login")
    resp.delete_cookie("access_token")
    return resp

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("dashboard.html", {"request": request, "user": user})
