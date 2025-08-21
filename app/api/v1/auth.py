# auth.py
from fastapi import APIRouter, Depends, HTTPException, Form
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserOut, Token
from app.core.security import get_password_hash, verify_password, create_access_token
from app.db.session import get_db
from datetime import timedelta
from app.core.logging import create_log
from fastapi.responses import RedirectResponse

router = APIRouter()

# ---- SIGNUP via HTML FORM ----
@router.post("/signup-form")
def signup_form(
    email: str = Form(...),
    full_name: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()
    print("new user is: ")
    print(user)
    if user:
        return RedirectResponse(url="/signup?error=Email already registered", status_code=303)

    hashed_pw = get_password_hash(password)
    new_user = User(
        email=email,
        hashed_password=hashed_pw,
        full_name=full_name,
        is_active=False
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    create_log(db, new_user.id, "SIGNUP")

    # Redirect back to login page after signup
    return RedirectResponse(url="/login?success=Account created, pending approval", status_code=303)


# ---- LOGIN via HTML FORM (already correct) ----
@router.post("/login-form")
def login_form(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == username).first()
    if not user or not verify_password(password, user.hashed_password):
        return RedirectResponse(url="/login?error=Invalid credentials", status_code=303)
    if not user.is_active:
        return RedirectResponse(url="/login?error=Account not approved yet", status_code=303)

    create_log(db, user.id, "LOGIN")

    return RedirectResponse(url="/home.html", status_code=303)
