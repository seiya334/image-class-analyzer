from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import httpx
from app.database import SessionLocal
from app.schemas.analysis import AnalysisRequest, AnalysisResponse, EstimatedData, AnalysisLogCreate
from app.models.ai_analysis_log import AnalysisLog
from app.config import settings

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze(request: AnalysisRequest, db: Session = Depends(get_db)):
    request_timestamp = datetime.now()

    try:
        async with httpx.AsyncClient(verify=False) as client:
            response = await client.post(settings.API_URL, json={"image_path": request.image_path})
            response.raise_for_status()
            api_response = response.json()

    except Exception as e:
        response_timestamp = datetime.now()
        log_data = AnalysisLogCreate(
            image_path=request.image_path,
            success=False,
            message=str(e),
            request_timestamp=request_timestamp,
            response_timestamp=response_timestamp
        )
        db_log = AnalysisLog(**log_data.dict())
        db.add(db_log)
        db.commit()
        return AnalysisResponse(
            success=False,
            message=str(e),
            estimated_data=EstimatedData()
        )

    response_timestamp = datetime.now()
    log_data = AnalysisLogCreate(
        image_path=request.image_path,
        success=api_response.get("success", False),
        message=api_response.get("message", ""),
        class_=api_response.get("estimated_data", {}).get("class"),
        confidence=api_response.get("estimated_data", {}).get("confidence"),
        request_timestamp=request_timestamp,
        response_timestamp=response_timestamp
    )
    db_log = AnalysisLog(**log_data.dict())
    db.add(db_log)
    db.commit()

    return AnalysisResponse(
        success=api_response.get("success", False),
        message=api_response.get("message", ""),
        estimated_data=EstimatedData(
            class_=api_response.get("estimated_data", {}).get("class"),
            confidence=api_response.get("estimated_data", {}).get("confidence")
        )
    )

@router.get("/logs")
def get_logs(db: Session = Depends(get_db)):
    logs = db.query(AnalysisLog).order_by(AnalysisLog.id.desc()).all()
    return [
        {
            "id": log.id,
            "image_path": log.image_path,
            "success": log.success,
            "message": log.message,
            "class": log.class_,
            "confidence": log.confidence,
            "request_timestamp": log.request_timestamp,
            "response_timestamp": log.response_timestamp,
        }
        for log in logs
    ]