from typing import List, Optional
from ..models.metadata import Metadata, MetadataCreate, MetadataUpdate
import uuid
from datetime import datetime


class MetadataService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.metadata_entries: List[Metadata] = []

    async def create_metadata(self, metadata_data: MetadataCreate) -> Metadata:
        """Create new metadata entry"""
        metadata = Metadata(
            id=str(uuid.uuid4()),
            content_id=metadata_data.content_id,
            chapter_id=metadata_data.chapter_id,
            tags=metadata_data.tags,
            keywords=metadata_data.keywords,
            difficulty_level=metadata_data.difficulty_level,
            related_content=metadata_data.related_content,
            updated_at=datetime.utcnow()
        )
        self.metadata_entries.append(metadata)
        return metadata

    async def get_metadata_by_id(self, metadata_id: str) -> Optional[Metadata]:
        """Get metadata by its ID"""
        for metadata in self.metadata_entries:
            if metadata.id == metadata_id:
                return metadata
        return None

    async def get_metadata_by_content(self, content_id: str) -> Optional[Metadata]:
        """Get metadata associated with a content ID"""
        for metadata in self.metadata_entries:
            if metadata.content_id == content_id:
                return metadata
        return None

    async def get_metadata_by_chapter(self, chapter_id: str) -> List[Metadata]:
        """Get all metadata associated with a chapter ID"""
        return [metadata for metadata in self.metadata_entries if metadata.chapter_id == chapter_id]

    async def list_metadata(self) -> List[Metadata]:
        """List all metadata entries"""
        return self.metadata_entries

    async def update_metadata(self, metadata_id: str, metadata_data: MetadataUpdate) -> Optional[Metadata]:
        """Update metadata"""
        for i, metadata in enumerate(self.metadata_entries):
            if metadata.id == metadata_id:
                updated_data = metadata_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.metadata_entries[i], field, value)
                self.metadata_entries[i].updated_at = datetime.utcnow()
                return self.metadata_entries[i]
        return None

    async def delete_metadata(self, metadata_id: str) -> bool:
        """Delete metadata"""
        for i, metadata in enumerate(self.metadata_entries):
            if metadata.id == metadata_id:
                del self.metadata_entries[i]
                return True
        return False