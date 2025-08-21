from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api import deps
from app.models.user import User
from app.models.log import UserLog
from app.schemas.log import UserLogOut
from app.schemas.user import ApprovedUserOut
from app.db.session import get_db
from app.core.logging import create_log
from typing import List, Optional

router = APIRouter()

@router.get("/pending-users")
def get_pending_users(db: Session = Depends(get_db)):
    return db.query(User).filter(User.is_active == False).all()

@router.get("/approved-users")
def get_approved_users(db: Session = Depends(get_db)):
    return db.query(User).filter(User.is_active == True).all()

@router.put("/approve/{user_id}")
def approve_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).get(user_id)
    user.is_active = True
    db.commit()
    return {"message": "User approved"}

@router.delete("/delete/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).get(user_id)
    db.delete(user)
    db.commit()
    return {"message": "User deleted"}

@router.get("/logs")
def get_logs(
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    #current_admin: User = Depends(deps.admin_required)
):
    query = db.query(
        UserLog.id,
        User.email.label("email"),
        User.full_name.label("full_name"),
        UserLog.action,
        UserLog.timestamp
    ).join(User, User.id == UserLog.user_id)

    if user_id:
        query = query.filter(UserLog.user_id == user_id)

    # Return ORM-friendly objects for Pydantic
    return [
        UserLogOut(
            id=row.id,
            email=row.email,
            full_name=row.full_name,
            action=row.action,
            timestamp=row.timestamp
        )
        for row in query.all()
    ]
