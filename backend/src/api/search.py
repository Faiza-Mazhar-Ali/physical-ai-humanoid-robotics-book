from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from ..models.query import UserQueryCreate
from ..models.response import AIAssistantResponse
from ..services.query_service import QueryService
from ..services.response_service import ResponseService
from ..services.ai_assistant_service import AIAssistantService

router = APIRouter()

# Initialize services
query_service = QueryService()
response_service = ResponseService()
ai_assistant_service = AIAssistantService()


@router.post("/query/global", response_model=AIAssistantResponse)
async def global_search_endpoint(query_data: UserQueryCreate):
    """
    Endpoint for global book search using semantic search
    """
    # Set the query type to global_search
    query_data.query_type = "global_search"
    
    # Create the query in the system
    user_query = await query_service.create_query(query_data)
    
    # Process the query with the AI assistant
    success = await ai_assistant_service.handle_user_query(user_query)
    
    if not success:
        raise HTTPException(status_code=500, detail="Error processing the query")
    
    # Retrieve and return the response
    response = await response_service.get_response_by_query(user_query.id)
    if not response:
        raise HTTPException(status_code=500, detail="Error retrieving response")
    
    return response


@router.post("/query/selected-text", response_model=AIAssistantResponse)
async def selected_text_search_endpoint(query_data: UserQueryCreate):
    """
    Endpoint for selected-text-only query
    """
    # Set the query type to selected_text
    query_data.query_type = "selected_text"
    
    # Validate that selected text is provided
    if not query_data.selected_text:
        raise HTTPException(
            status_code=400, 
            detail="selected_text is required for selected-text queries"
        )
    
    # Create the query in the system
    user_query = await query_service.create_query(query_data)
    
    # Process the query with the AI assistant
    success = await ai_assistant_service.handle_user_query(user_query)
    
    if not success:
        raise HTTPException(status_code=500, detail="Error processing the query")
    
    # Retrieve and return the response
    response = await response_service.get_response_by_query(user_query.id)
    if not response:
        raise HTTPException(status_code=500, detail="Error retrieving response")
    
    return response