from typing import Optional, List

from models.board import Board
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified
from schemas.board import BoardUpdate

# Helper function to determine game status
def get_game_status(board: list) -> str:
    lines = [
        # rows
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        # columns
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        # diagonals
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]
    for line in lines:
        if line[0] and line[0] == line[1] == line[2]:
            return f"{line[0]}_wins"

    if all(cell is not None for row in board for cell in row):
        return "draw"

    return "ongoing"


# Create a new board
def create_board(db: Session) -> Optional[Board]:
    try:
        db_board = Board()
        db.add(db_board)
        db.commit()
        db.refresh(db_board)
        return db_board
    except Exception as e:
        # Rollback the transaction in case of an error to release any locks
        db.rollback()
        print(f"Error creating board: {e}")
        raise


# Get all boards
def get_boards(db: Session) -> List[Board]:
    try:
        return db.query(Board).all()
    except Exception as e:
        print(f"Error fetching boards: {e}")
        raise


# Get a board by ID
def get_board(db: Session, board_id: int) -> Optional[Board]:
    try:
        return db.query(Board).filter(Board.id == board_id).first()
    except Exception as e:
        print(f"Error fetching board: {e}")
        raise


# Update a board
def update_board(db: Session, board_id: int, board: BoardUpdate) -> Optional[Board]:
    try:
        # Find the board in the database and lock the row for this transaction
        db_board = db.query(Board).filter(Board.id == board_id).with_for_update().first()

        #check if board exists
        if db_board is None:
            return None

        # Ensure current_player is uppercase for consistency
        board.current_player = board.current_player.upper()

        # Validate the move
        if db_board.status != "ongoing":
            raise ValueError(f"Game is already over: {db_board.status}")
        if board.current_player not in ("X", "O"):
            raise ValueError("current_player must be 'X' or 'O'")
        if board.current_player != db_board.current_player:
            raise ValueError(f"It is {db_board.current_player}'s turn")
        if db_board.board[board.row][board.col] is not None:
            raise ValueError("Position is already taken")

        db_board.board[board.row][board.col] = board.current_player

        # Update the game status after the move
        db_board.status = get_game_status(db_board.board)

        if db_board.status == "ongoing":
            db_board.current_player = "O" if db_board.current_player == "X" else "X"
        
        # Mark the board as modified so SQLAlchemy knows to update it
        flag_modified(db_board, "board")

        # Commit the transaction to save changes and release the lock
        # Refresh the instance to get the latest data from the database
        db.commit()
        db.refresh(db_board)
        return db_board
    except Exception as e:
        # Rollback the transaction in case of an error to release any locks
        db.rollback()
        print(f"Error updating board: {e}")
        raise


# Delete a board
def delete_board(db: Session, board_id: int) -> bool:
    try:
        # Find the board in the database and lock the row for this transaction
        db_board = db.query(Board).filter(Board.id == board_id).with_for_update().first()

        #check if board exists
        if db_board is None:
            return False

        db.delete(db_board)
        db.commit()
        return True
    except Exception as e:
        # Rollback the transaction in case of an error to release any locks
        db.rollback()
        print(f"Error deleting board: {e}")
        raise
