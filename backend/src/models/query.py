from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserQueryBase(BaseModel):
    user_id: Optional[str] = None
    query_text: str
    query_type: str  # 'global_search' or 'selected_text'
    selected_text: Optional[str] = None
    session_id: Optional[str] = None


class UserQueryCreate(UserQueryBase):
    pass


class UserQueryUpdate(BaseModel):
    query_text: Optional[str] = None
    query_type: Optional[str] = None
    selected_text: Optional[str] = None


class UserQuery(UserQueryBase):
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True