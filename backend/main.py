from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from database import create_db_and_tables, engine
from router import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("creating database connection")
    create_db_and_tables()
    yield

    engine.dispose()

    print("Database connection closed")

app = FastAPI(lifespan=lifespan)

app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


if __name__ == "__main__":
    uvicorn.run(app, port=8000)
