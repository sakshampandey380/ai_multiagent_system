from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.services.admin_service import AdminService


router = APIRouter(prefix="/api/admin", tags=["admin"])
service = AdminService()


@router.get("/overview")
def overview(db: Session = Depends(get_db)):
    return service.overview(db)
