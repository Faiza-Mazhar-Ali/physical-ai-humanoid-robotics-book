from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class AIAssistantResponseBase(BaseModel):
    query_id: str
    response_text: str
    source_chunks: List[str]
    confidence_score: float
    was_refused: bool


class AIAssistantResponseCreate(AIAssistantResponseBase):
    pass


class AIAssistantResponseUpdate(BaseModel):
    response_text: Optional[str] = None
    confidence_score: Optional[float] = None
    was_refused: Optional[bool] = None


class AIAssistantResponse(AIAssistantResponseBase):
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True