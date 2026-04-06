from typing import List

from fastapi import APIRouter, Depends, HTTPException, Security
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas.board import BoardRead, BoardUpdate
from repositories.board import create_board, get_board, update_board, get_boards, delete_board
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

import os
from dotenv import load_dotenv

load_dotenv()

SECRET_TOKEN = os.getenv("SECRET_TOKEN")

router = APIRouter(prefix="/boards", tags=["boards"])
security = HTTPBearer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    # Implement your token verification logic here
    if token != SECRET_TOKEN:
        raise HTTPException(status_code=403, detail="Invalid token")


# Create a new board
@router.post('/', response_model=BoardRead)
def create_board_endpoint(db: Session = Depends(get_db), _=Depends(verify_token)):
    try:
        return create_board(db)
    except Exception as e:
        print(f"Error creating board: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Get all boards
@router.get('/', response_model=List[BoardRead])
def get_boards_endpoint(db: Session = Depends(get_db), _=Depends(verify_token)):
    try:
        return get_boards(db)
    except Exception as e:
        print(f"Error retrieving boards: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Get a board by ID
@router.get('/{board_id}', response_model=BoardRead)
def get_board_endpoint(board_id: int, db: Session = Depends(get_db), _=Depends(verify_token)):
    try:
        db_board = get_board(db, board_id)
        if db_board is None:
            raise HTTPException(status_code=404, detail="Board not found")
        return db_board
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error retrieving board: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Update a board
@router.put('/{board_id}', response_model=BoardRead)
def update_board_endpoint(board_id: int, board: BoardUpdate, db: Session = Depends(get_db), _=Depends(verify_token)):
    try:
        db_board = update_board(db, board_id, board)
        if db_board is None:
            raise HTTPException(status_code=404, detail="Board not found")
        return db_board
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error updating board: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Delete a board
@router.delete('/{board_id}')
def delete_board_endpoint(board_id: int, db: Session = Depends(get_db), _=Depends(verify_token)):
    try:
        deleted = delete_board(db, board_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Board not found")
        return {"detail": "Board deleted"}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error deleting board: {e}")
        raise HTTPException(status_code=500, detail=str(e))
