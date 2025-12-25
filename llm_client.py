"""
OpenAI client setup and configuration.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_openai_client() -> OpenAI:
    """
    Creates and returns an OpenAI client instance using the API key from .env file.
    
    Returns:
        OpenAI client instance
        
    Raises:
        ValueError: If OPENAI_API_KEY is not set in environment variables
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        raise ValueError(
            "OPENAI_API_KEY not found in environment variables. "
            "Please set it in your .env file."
        )
    
    return OpenAI(api_key=api_key)


# Create a global client instance (lazy initialization)
_client: OpenAI | None = None


def get_client() -> OpenAI:
    """
    Gets or creates the global OpenAI client instance.
    
    Returns:
        OpenAI client instance
    """
    global _client
    if _client is None:
        _client = get_openai_client()
    return _client

