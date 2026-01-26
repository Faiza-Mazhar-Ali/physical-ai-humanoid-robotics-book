from typing import List, Optional
from ..models.content import BookContent, BookContentCreate, BookContentUpdate
import uuid
from datetime import datetime


class ContentService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.contents: List[BookContent] = []

    async def create_content(self, content_data: BookContentCreate) -> BookContent:
        """Create new book content"""
        content = BookContent(
            id=str(uuid.uuid4()),
            chapter_id=content_data.chapter_id,
            content_type=content_data.content_type,
            content=content_data.content,
            metadata=content_data.metadata,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self.contents.append(content)
        return content

    async def get_content_by_id(self, content_id: str) -> Optional[BookContent]:
        """Get content by its ID"""
        for content in self.contents:
            if content.id == content_id:
                return content
        return None

    async def get_content_by_chapter(self, chapter_id: str) -> List[BookContent]:
        """Get all content associated with a chapter"""
        return [content for content in self.contents if content.chapter_id == chapter_id]

    async def list_contents(self) -> List[BookContent]:
        """List all contents"""
        return self.contents

    async def update_content(self, content_id: str, content_data: BookContentUpdate) -> Optional[BookContent]:
        """Update content"""
        for i, content in enumerate(self.contents):
            if content.id == content_id:
                updated_data = content_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.contents[i], field, value)
                self.contents[i].updated_at = datetime.utcnow()
                return self.contents[i]
        return None

    async def delete_content(self, content_id: str) -> bool:
        """Delete content"""
        for i, content in enumerate(self.contents):
            if content.id == content_id:
                del self.contents[i]
                return True
        return False