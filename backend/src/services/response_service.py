from typing import List, Optional
from ..models.response import AIAssistantResponse, AIAssistantResponseCreate, AIAssistantResponseUpdate
import uuid
from datetime import datetime


class ResponseService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.responses: List[AIAssistantResponse] = []

    async def create_response(self, response_data: AIAssistantResponseCreate) -> AIAssistantResponse:
        """Create a new AI assistant response"""
        response = AIAssistantResponse(
            id=str(uuid.uuid4()),
            query_id=response_data.query_id,
            response_text=response_data.response_text,
            source_chunks=response_data.source_chunks,
            confidence_score=response_data.confidence_score,
            was_refused=response_data.was_refused,
            timestamp=datetime.utcnow()
        )
        self.responses.append(response)
        return response

    async def get_response_by_id(self, response_id: str) -> Optional[AIAssistantResponse]:
        """Get a response by its ID"""
        for response in self.responses:
            if response.id == response_id:
                return response
        return None

    async def get_response_by_query(self, query_id: str) -> Optional[AIAssistantResponse]:
        """Get the response associated with a specific query"""
        for response in self.responses:
            if response.query_id == query_id:
                return response
        return None

    async def list_responses(self) -> List[AIAssistantResponse]:
        """List all responses"""
        return self.responses

    async def update_response(self, response_id: str, response_data: AIAssistantResponseUpdate) -> Optional[AIAssistantResponse]:
        """Update a response"""
        for i, response in enumerate(self.responses):
            if response.id == response_id:
                updated_data = response_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.responses[i], field, value)
                return self.responses[i]
        return None

    async def delete_response(self, response_id: str) -> bool:
        """Delete a response"""
        for i, response in enumerate(self.responses):
            if response.id == response_id:
                del self.responses[i]
                return True
        return False