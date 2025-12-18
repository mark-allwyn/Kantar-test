"""
Embedding Service Factory

Factory pattern for creating embedding services from different providers.
"""

from typing import Optional
from .base_embeddings import BaseEmbeddingService
from .embeddings import EmbeddingService  # OpenAI
from .gemini_embeddings import GeminiEmbeddingService


def create_embedding_service(provider: str = "openai",
                            model_id: Optional[str] = None,
                            api_key: Optional[str] = None) -> BaseEmbeddingService:
    """
    Factory function to create embedding services for different providers.

    Args:
        provider: Provider name ("openai" or "gemini")
        model_id: Model identifier (provider-specific, uses default if None)
        api_key: API key for the provider (uses env var if None)

    Returns:
        Initialized embedding service instance

    Raises:
        ValueError: If provider is not supported

    Examples:
        # OpenAI embeddings
        service = create_embedding_service("openai", "text-embedding-3-small")

        # Google Gemini embeddings
        service = create_embedding_service("gemini", "text-embedding-004")

        # Use defaults
        service = create_embedding_service("openai")  # Uses text-embedding-3-small
    """
    provider = provider.lower()

    if provider == "openai":
        default_model = "text-embedding-3-small"
        return EmbeddingService(
            model_id=model_id or default_model,
            api_key=api_key
        )

    elif provider == "gemini":
        default_model = "text-embedding-004"
        return GeminiEmbeddingService(
            model_id=model_id or default_model,
            api_key=api_key
        )

    else:
        raise ValueError(
            f"Unsupported embedding provider: {provider}. "
            f"Supported providers: openai, gemini"
        )


# Model recommendations by provider
RECOMMENDED_EMBEDDING_MODELS = {
    "openai": [
        "text-embedding-3-small",  # 1536 dims, cost-effective
        "text-embedding-3-large",  # 3072 dims, higher quality
        "text-embedding-ada-002",  # Legacy model
    ],
    "gemini": [
        "text-embedding-004",              # Latest Gemini embedding (768 dims)
        "text-multilingual-embedding-002", # Multilingual support (768 dims)
    ]
}


def get_recommended_embedding_models(provider: str) -> list:
    """Get list of recommended embedding models for a provider."""
    return RECOMMENDED_EMBEDDING_MODELS.get(provider.lower(), [])
