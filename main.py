from fastapi import FastAPI
from pydantic import BaseModel
from database import SessionLocal, engine, Base
from routers.board import router as board_router
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)

app = FastAPI();

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(board_router)

@app.get('/')
def foo(): 
	return {'message': 'It works!'}
