from typing import List, Optional
from ..models.chapter import BookChapter, BookChapterCreate, BookChapterUpdate
import uuid
from datetime import datetime


class ChapterService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.chapters: List[BookChapter] = []

    async def create_chapter(self, chapter_data: BookChapterCreate) -> BookChapter:
        """Create a new book chapter"""
        chapter = BookChapter(
            id=str(uuid.uuid4()),
            title=chapter_data.title,
            slug=chapter_data.slug,
            content=chapter_data.content,
            learning_objectives=chapter_data.learning_objectives,
            architecture_diagrams=chapter_data.architecture_diagrams,
            practical_examples=chapter_data.practical_examples,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            version="1.0.0"
        )
        self.chapters.append(chapter)
        return chapter

    async def get_chapter_by_id(self, chapter_id: str) -> Optional[BookChapter]:
        """Get a chapter by its ID"""
        for chapter in self.chapters:
            if chapter.id == chapter_id:
                return chapter
        return None

    async def get_chapter_by_slug(self, slug: str) -> Optional[BookChapter]:
        """Get a chapter by its slug"""
        for chapter in self.chapters:
            if chapter.slug == slug:
                return chapter
        return None

    async def list_chapters(self) -> List[BookChapter]:
        """List all chapters"""
        return self.chapters

    async def update_chapter(self, chapter_id: str, chapter_data: BookChapterUpdate) -> Optional[BookChapter]:
        """Update a chapter"""
        for i, chapter in enumerate(self.chapters):
            if chapter.id == chapter_id:
                updated_data = chapter_data.dict(exclude_unset=True)
                for field, value in updated_data.items():
                    if value is not None:
                        setattr(self.chapters[i], field, value)
                self.chapters[i].updated_at = datetime.utcnow()
                return self.chapters[i]
        return None

    async def delete_chapter(self, chapter_id: str) -> bool:
        """Delete a chapter"""
        for i, chapter in enumerate(self.chapters):
            if chapter.id == chapter_id:
                del self.chapters[i]
                return True
        return False