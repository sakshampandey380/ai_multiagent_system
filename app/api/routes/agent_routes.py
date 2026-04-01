from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.agents.orchestrator_agent import OrchestratorAgent
from app.dependencies import get_current_user, get_db


router = APIRouter(prefix="/api/agents", tags=["agents"])
orchestrator = OrchestratorAgent()


class JourneyPayload(BaseModel):
    niche: str = ""


@router.post("/journey")
def journey(payload: JourneyPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return orchestrator.launch_journey(db, user_id=user.id, niche=payload.niche)
