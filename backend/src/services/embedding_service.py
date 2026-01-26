from typing import List
from ..models.content import BookContent
from ..models.vector_index import VectorIndexCreate
from ..services.vector_service import VectorIndexService
from ..services.metadata_service import MetadataService
from sentence_transformers import SentenceTransformer
import numpy as np


class EmbeddingService:
    def __init__(self):
        # Initialize the sentence transformer model for creating embeddings
        # In a real implementation, you might want to use a more specific model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.vector_service = VectorIndexService()
        self.metadata_service = MetadataService()

    async def create_embeddings_for_content(self, content: BookContent) -> List[str]:
        """
        Create embeddings for a piece of book content and store them in the vector database
        """
        # Chunk the content into smaller pieces for better semantic search
        chunks = self._chunk_content(content.content)
        
        vector_ids = []
        for chunk in chunks:
            # Create embedding for the chunk
            embedding = self.model.encode([chunk]).tolist()[0]  # Convert to list for JSON serialization
            
            # Create vector index entry
            vector_data = VectorIndexCreate(
                content_id=content.id,
                chapter_id=content.chapter_id,
                content_chunk=chunk,
                embedding=embedding,
                metadata={"content_type": content.content_type}
            )
            
            # Store in vector database
            vector_entry = await self.vector_service.create_vector_index(vector_data)
            vector_ids.append(vector_entry.id)
        
        return vector_ids

    def _chunk_content(self, content: str, max_chunk_size: int = 500) -> List[str]:
        """
        Split content into chunks of approximately max_chunk_size words
        """
        sentences = content.split('. ')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk.split()) + len(sentence.split()) <= max_chunk_size:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        # Add the last chunk if it exists
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

    async def update_embeddings_for_content(self, content_id: str, new_content: str):
        """
        Update embeddings when content is updated
        """
        # In a real implementation, this would:
        # 1. Find existing vector entries for this content
        # 2. Delete them
        # 3. Create new embeddings for the updated content
        pass

    async def delete_embeddings_for_content(self, content_id: str):
        """
        Remove embeddings when content is deleted
        """
        # In a real implementation, this would find and delete all vector entries
        # associated with the given content_id
        pass