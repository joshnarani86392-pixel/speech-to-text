from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class TranscriptionCreate(BaseModel):
    text: str
    language: str = "auto"


class TranscriptionUpdate(BaseModel):
    text: Optional[str] = None
    language: Optional[str] = None


class TranscriptionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    text: str
    language: str
    created_at: datetime
    updated_at: datetime