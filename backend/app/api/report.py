from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import SessionLocal
from ..models import Run
from ..schemas import GenerateRequest, GenerateResponse, StatusResponse

router = APIRouter(prefix="/api/report", tags=["report"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/generate", response_model=GenerateResponse)
def generate_report(req: GenerateRequest, db: Session = Depends(get_db)):
    ticker = req.ticker.strip().upper()

    run = Run(ticker=ticker, status="queued", progress=0, updated_at=datetime.utcnow())
    db.add(run)
    db.commit()
    db.refresh(run)

    return GenerateResponse(run_id=run.id)

@router.get("/status/{run_id}", response_model=StatusResponse)
def get_status(run_id: str, db: Session = Depends(get_db)):
    run = db.get(Run, run_id)
    if not run:
        raise HTTPException(status_code=404, detail="run_id not found")

    return StatusResponse(
        run_id=run.id,
        ticker=run.ticker,
        status=run.status,
        progress=run.progress,
        error=run.error,
    )
