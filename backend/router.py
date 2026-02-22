from sqlmodel import Session

from model import Feedback
from fastapi import APIRouter, Depends
from service import FeedbackService
from database import get_session

router = APIRouter(prefix="/api", tags=["Feedback"])

def get_feedback_service(session: Session = Depends(get_session)):
    return FeedbackService(session)

@router.get("/")
async def get_feedbacks(service: FeedbackService = Depends(get_feedback_service)):
    return service.all()

@router.post("/feedback")
async def create_feedback(feedback: Feedback, service: FeedbackService = Depends(get_feedback_service)):
    return service.create(feedback)

