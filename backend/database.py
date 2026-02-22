from sqlalchemy.orm import sessionmaker
from sqlmodel import create_engine, SQLModel, Session

sqlite_file_name = "feedback.db"
engine = create_engine(f"sqlite:///{sqlite_file_name}", echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session