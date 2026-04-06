from database import Base
from sqlalchemy import JSON, Column, Integer, String, null  

class Board(Base):
    __tablename__ = "boards"

    id: int = Column(Integer, primary_key=True, index=True)
    board: list = Column(JSON, default=lambda: [[None]*3 for _ in range(3)])
    current_player: str = Column(String, default="X")
    status: str = Column(String, default="ongoing")