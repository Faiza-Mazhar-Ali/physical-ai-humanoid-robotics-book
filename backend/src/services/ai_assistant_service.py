from typing import List, Optional
from ..models.query import UserQuery
from ..models.response import AIAssistantResponseCreate
from ..models.vector_index import VectorIndex
from ..services.response_service import ResponseService
from ..services.vector_service import VectorIndexService
from sentence_transformers import SentenceTransformer
import openai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AIAssistantService:
    def __init__(self):
        # Initialize the sentence transformer model for encoding queries
        self.encoder_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.response_service = ResponseService()
        self.vector_service = VectorIndexService()
        
        # Initialize OpenAI client
        openai.api_key = os.getenv("OPENAI_API_KEY")

    async def process_global_search_query(self, user_query: UserQuery) -> Optional[str]:
        """
        Process a global search query against the entire book content
        """
        # Encode the query to create an embedding
        query_embedding = self.encoder_model.encode([user_query.query_text]).tolist()[0]
        
        # Search for relevant content chunks in the vector database
        relevant_chunks = await self.vector_service.search_vectors(query_embedding, top_k=5)
        
        if not relevant_chunks:
            # No relevant content found
            return None
        
        # Prepare context from the relevant chunks
        context = self._prepare_context_from_chunks(relevant_chunks)
        
        # Generate response using the LLM
        response_text = await self._generate_response_with_llm(user_query.query_text, context)
        
        return response_text

    async def process_selected_text_query(self, user_query: UserQuery) -> Optional[str]:
        """
        Process a selected-text query using only the provided selected text as context
        """
        if not user_query.selected_text:
            # No selected text provided
            return None
        
        # Prepare context from the selected text only
        context = user_query.selected_text
        
        # Generate response using the LLM
        response_text = await self._generate_response_with_llm(user_query.query_text, context)
        
        return response_text

    def _prepare_context_from_chunks(self, chunks: List[VectorIndex]) -> str:
        """
        Prepare context string from vector index chunks
        """
        context_parts = []
        for chunk in chunks:
            context_parts.append(f"Section: {chunk.content_chunk}")
        
        return "\n\n".join(context_parts)

    async def _generate_response_with_llm(self, query: str, context: str) -> str:
        """
        Generate a response using the LLM with the provided context
        """
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # Or another appropriate model
                messages=[
                    {
                        "role": "system",
                        "content": "You are an AI assistant for a book on Physical AI and Humanoid Robotics. "
                                   "Answer questions based only on the provided context. "
                                   "If the context doesn't contain enough information to answer the question, "
                                   "politely explain that you cannot answer based on the provided text."
                    },
                    {
                        "role": "user",
                        "content": f"Context: {context}\n\nQuestion: {query}\n\nPlease provide an answer based only on the context provided."
                    }
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            return response.choices[0].message['content'].strip()
        except Exception as e:
            print(f"Error generating response with LLM: {e}")
            return "I'm sorry, but I encountered an error while processing your request."

    async def handle_user_query(self, user_query: UserQuery) -> bool:
        """
        Main method to handle a user query and create a response
        """
        response_text = None
        was_refused = False
        
        if user_query.query_type == "global_search":
            response_text = await self.process_global_search_query(user_query)
        elif user_query.query_type == "selected_text":
            response_text = await self.process_selected_text_query(user_query)
        else:
            # Unknown query type
            was_refused = True
        
        if response_text is None:
            # No answer could be generated from the available context
            response_text = (
                "I'm sorry, but I couldn't find relevant information in the book to answer your question. "
                "Please try rephrasing your question or check another section of the book."
            )
            was_refused = True
        
        # Create response object
        response_data = AIAssistantResponseCreate(
            query_id=user_query.id,
            response_text=response_text,
            source_chunks=[chunk.id for chunk in await self.vector_service.get_vectors_by_content(user_query.id)] if not was_refused else [],
            confidence_score=0.8,  # Placeholder - in a real implementation, this would be calculated
            was_refused=was_refused
        )
        
        # Save the response
        await self.response_service.create_response(response_data)
        
        return True