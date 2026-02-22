from sqlmodel import SQLModel, Field
from typing import Optional


class Feedback(SQLModel, table=True):
    __tablename__ = "feedback"
    id: Optional[int | None] = Field(default=None, primary_key=True)
    name: str = Field(default=None)
    message: str = Field(default=None)


