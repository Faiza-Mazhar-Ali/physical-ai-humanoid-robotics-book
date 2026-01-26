from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime


class VectorIndexBase(BaseModel):
    content_id: str
    chapter_id: str
    content_chunk: str
    embedding: List[float]
    metadata: Optional[Dict] = {}


class VectorIndexCreate(VectorIndexBase):
    pass


class VectorIndexUpdate(BaseModel):
    content_chunk: Optional[str] = None
    embedding: Optional[List[float]] = None
    metadata: Optional[Dict] = None


class VectorIndex(VectorIndexBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True