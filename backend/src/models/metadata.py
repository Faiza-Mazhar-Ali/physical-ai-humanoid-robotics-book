from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class MetadataBase(BaseModel):
    content_id: str
    chapter_id: str
    tags: List[str]
    keywords: List[str]
    difficulty_level: str  # 'beginner', 'intermediate', 'advanced'
    related_content: List[str]


class MetadataCreate(MetadataBase):
    pass


class MetadataUpdate(BaseModel):
    tags: Optional[List[str]] = None
    keywords: Optional[List[str]] = None
    difficulty_level: Optional[str] = None
    related_content: Optional[List[str]] = None


class Metadata(MetadataBase):
    id: str
    updated_at: datetime

    class Config:
        from_attributes = True