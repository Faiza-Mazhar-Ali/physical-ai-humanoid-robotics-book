from typing import Dict, Any
import re


def validate_book_content(content: str) -> Dict[str, Any]:
    """
    Validate book content according to specifications
    """
    errors = []
    
    # Check if content is not empty
    if not content or not content.strip():
        errors.append("Content cannot be empty")
    
    # Check for minimum length (to ensure substantial content)
    if len(content) < 10:
        errors.append("Content is too short, must have at least 10 characters")
    
    # Check for basic markdown structure (optional)
    # This is a simple check - in a real implementation, you might want more thorough validation
    if not re.search(r'^# .+', content, re.MULTILINE):
        errors.append("Content should include at least one heading")
    
    # Check for learning objectives if this is a chapter introduction
    if "learning objectives" in content.lower() and "by the end of this" not in content.lower():
        errors.append("Learning objectives section should include expected outcomes")
    
    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }


def validate_book_title(title: str) -> Dict[str, Any]:
    """
    Validate book chapter title
    """
    errors = []
    
    if not title or not title.strip():
        errors.append("Title cannot be empty")
    
    if len(title) > 200:
        errors.append("Title is too long, must be less than 200 characters")
    
    # Check for special characters that might cause issues
    if re.search(r'[<>:"/\\|?*]', title):
        errors.append("Title contains invalid characters")
    
    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }


def validate_slug(slug: str) -> Dict[str, Any]:
    """
    Validate URL-friendly slug
    """
    errors = []
    
    if not slug or not slug.strip():
        errors.append("Slug cannot be empty")
    
    if len(slug) > 100:
        errors.append("Slug is too long, must be less than 100 characters")
    
    # Check if slug is URL-friendly
    if not re.match(r'^[a-z0-9]+(?:-[a-z0-9]+)*$', slug):
        errors.append("Slug must be URL-friendly (lowercase, hyphens only)")
    
    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }