from pydantic import BaseModel, ConfigDict, field_validator  
from typing import Optional

class BoardCreate(BaseModel):
    board: list = [[None, None, None], [None, None, None], [None, None, None]]  

class BoardRead(BaseModel):
    # This allows Pydantic to read from SQLAlchemy models directly
    # Can work without this, but it's recommended to avoid issues with attribute access
    model_config = ConfigDict(from_attributes=True)

    id: int
    board: list
    current_player: Optional[str] = None
    status: Optional[str] = "ongoing"
  

class BoardUpdate(BaseModel):
    row: int
    col: int
    current_player: Optional[str] = None

    # Validate that row and col are between 0 and 2
    @field_validator('row', 'col')
    @classmethod
    def validate_position(cls, value):
        if value < 0 or value > 2:
            raise ValueError('Row and column must be between 0 and 2')
        return value

class BoardDelete(BaseModel):
    id: int