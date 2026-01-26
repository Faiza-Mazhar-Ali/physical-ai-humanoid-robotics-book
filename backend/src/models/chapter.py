from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class BookChapterBase(BaseModel):
    title: str
    slug: str
    learning_objectives: List[str]
    architecture_diagrams: Optional[List[str]] = []
    practical_examples: Optional[List[dict]] = []


class BookChapterCreate(BookChapterBase):
    content: str


class BookChapterUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    learning_objectives: Optional[List[str]] = None
    architecture_diagrams: Optional[List[str]] = None
    practical_examples: Optional[List[dict]] = None


class BookChapter(BookChapterBase):
    id: str
    content: str
    created_at: datetime
    updated_at: datetime
    version: str

    class Config:
        from_attributes = True