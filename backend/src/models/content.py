from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime


class BookContentBase(BaseModel):
    chapter_id: str
    content_type: str
    content: str
    metadata: Optional[Dict] = {}


class BookContentCreate(BookContentBase):
    pass


class BookContentUpdate(BaseModel):
    content: Optional[str] = None
    metadata: Optional[Dict] = None


class BookContent(BookContentBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True