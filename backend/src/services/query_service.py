from typing import List, Optional
from ..models.query import UserQuery, UserQueryCreate, UserQueryUpdate
import uuid
from datetime import datetime


class QueryService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.queries: List[UserQuery] = []

    async def create_query(self, query_data: UserQueryCreate) -> UserQuery:
        """Create a new user query"""
        query = UserQuery(
            id=str(uuid.uuid4()),
            user_id=query_data.user_id,
            query_text=query_data.query_text,
            query_type=query_data.query_type,
            selected_text=query_data.selected_text,
            session_id=query_data.session_id,
            timestamp=datetime.utcnow()
        )
        self.queries.append(query)
        return query

    async def get_query_by_id(self, query_id: str) -> Optional[UserQuery]:
        """Get a query by its ID"""
        for query in self.queries:
            if query.id == query_id:
                return query
        return None

    async def get_queries_by_session(self, session_id: str) -> List[UserQuery]:
        """Get all queries associated with a session"""
        return [query for query in self.queries if query.session_id == session_id]

    async def get_queries_by_user(self, user_id: str) -> List[UserQuery]:
        """Get all queries associated with a user"""
        return [query for query in self.queries if query.user_id == user_id]

    async def list_queries(self) -> List[UserQuery]:
        """List all queries"""
        return self.queries

    async def update_query(self, query_id: str, query_data: UserQueryUpdate) -> Optional[UserQuery]:
        """Update a query"""
        for i, query in enumerate(self.queries):
            if query.id == query_id:
                updated_data = query_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.queries[i], field, value)
                return self.queries[i]
        return None

    async def delete_query(self, query_id: str) -> bool:
        """Delete a query"""
        for i, query in enumerate(self.queries):
            if query.id == query_id:
                del self.queries[i]
                return True
        return False