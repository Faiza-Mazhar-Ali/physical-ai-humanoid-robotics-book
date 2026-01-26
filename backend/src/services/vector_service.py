from typing import List, Optional
from ..models.vector_index import VectorIndex, VectorIndexCreate, VectorIndexUpdate
import uuid
from datetime import datetime


class VectorIndexService:
    def __init__(self):
        # In a real implementation, this would connect to a vector database like Qdrant
        self.vector_indices: List[VectorIndex] = []

    async def create_vector_index(self, vector_data: VectorIndexCreate) -> VectorIndex:
        """Create a new vector index entry"""
        vector_index = VectorIndex(
            id=str(uuid.uuid4()),
            content_id=vector_data.content_id,
            chapter_id=vector_data.chapter_id,
            content_chunk=vector_data.content_chunk,
            embedding=vector_data.embedding,
            metadata=vector_data.metadata,
            created_at=datetime.utcnow()
        )
        self.vector_indices.append(vector_index)
        return vector_index

    async def get_vector_by_id(self, vector_id: str) -> Optional[VectorIndex]:
        """Get a vector by its ID"""
        for vector in self.vector_indices:
            if vector.id == vector_id:
                return vector
        return None

    async def get_vectors_by_content(self, content_id: str) -> List[VectorIndex]:
        """Get all vectors associated with a content ID"""
        return [vector for vector in self.vector_indices if vector.content_id == content_id]

    async def get_vectors_by_chapter(self, chapter_id: str) -> List[VectorIndex]:
        """Get all vectors associated with a chapter ID"""
        return [vector for vector in self.vector_indices if vector.chapter_id == chapter_id]

    async def list_vectors(self) -> List[VectorIndex]:
        """List all vector indices"""
        return self.vector_indices

    async def update_vector(self, vector_id: str, vector_data: VectorIndexUpdate) -> Optional[VectorIndex]:
        """Update a vector index"""
        for i, vector in enumerate(self.vector_indices):
            if vector.id == vector_id:
                updated_data = vector_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.vector_indices[i], field, value)
                return self.vector_indices[i]
        return None

    async def delete_vector(self, vector_id: str) -> bool:
        """Delete a vector index"""
        for i, vector in enumerate(self.vector_indices):
            if vector.id == vector_id:
                del self.vector_indices[i]
                return True
        return False

    async def search_vectors(self, query_embedding: List[float], top_k: int = 5) -> List[VectorIndex]:
        """
        Search for similar vectors using cosine similarity.
        In a real implementation, this would use a vector database's search functionality.
        """
        # This is a simplified implementation - in reality, you'd use a vector database
        # like Qdrant which has optimized similarity search
        import math

        def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
            dot_product = sum(a * b for a, b in zip(vec1, vec2))
            magnitude1 = math.sqrt(sum(a * a for a in vec1))
            magnitude2 = math.sqrt(sum(b * b for b in vec2))
            if magnitude1 == 0 or magnitude2 == 0:
                return 0
            return dot_product / (magnitude1 * magnitude2)

        # Calculate similarity scores
        similarities = []
        for vector in self.vector_indices:
            similarity = cosine_similarity(query_embedding, vector.embedding)
            similarities.append((vector, similarity))

        # Sort by similarity score in descending order
        similarities.sort(key=lambda x: x[1], reverse=True)

        # Return top_k results
        return [item[0] for item in similarities[:top_k]]