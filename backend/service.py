from sqlmodel import Session, select

from model import Feedback


class FeedbackService:

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, feedback: Feedback):
        if not len(feedback.name) >= 3:
            raise ValueError("Name must be at least 3 characters long")

        self.session.add(feedback)
        self.session.commit()
        self.session.refresh(feedback)
        return feedback

    def all(self):

        stmt = select(Feedback).order_by(Feedback.id)
        return self.session.exec(stmt).all()
