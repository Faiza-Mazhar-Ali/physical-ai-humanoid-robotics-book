import os
import secrets
from typing import Optional


class AuthService:
    """
    Simple authentication service for API access
    In a real implementation, this would use proper authentication methods like JWT
    """
    
    def __init__(self):
        # In a real implementation, this would be stored securely
        self.api_key = os.getenv("API_KEY", secrets.token_urlsafe(32))
    
    def validate_api_key(self, provided_key: str) -> bool:
        """
        Validate the provided API key
        """
        if not provided_key:
            return False
        
        # In a real implementation, use a constant-time comparison
        return secrets.compare_digest(self.api_key, provided_key)
    
    def generate_api_key(self) -> str:
        """
        Generate a new API key
        """
        return secrets.token_urlsafe(32)


# Create a global instance of the auth service
auth_service = AuthService()