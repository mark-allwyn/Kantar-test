"""
Base Embedding Service

Abstract base class for embedding providers (OpenAI, Google, etc.)
"""

from abc import ABC, abstractmethod
from typing import List, Optional
import numpy as np


class BaseEmbeddingService(ABC):
    """Abstract base class for embedding services"""

    def __init__(self, model_id: str, api_key: Optional[str] = None):
        """
        Initialize the embedding service.

        Args:
            model_id: Model identifier (provider-specific)
            api_key: API key for the provider
        """
        self.model_id = model_id
        self.api_key = api_key
        self.max_retries = 3
        self.retry_delay = 1  # seconds

    @abstractmethod
    def embed_texts(self, texts: List[str]) -> np.ndarray:
        """
        Generate embeddings for a list of texts.

        Args:
            texts: List of text strings to embed

        Returns:
            numpy array of shape (n_texts, embedding_dim)
        """
        pass

    @abstractmethod
    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of embeddings for this model.

        Returns:
            Embedding dimension
        """
        pass

    def embed_single(self, text: str) -> np.ndarray:
        """
        Generate embedding for a single text.

        Default implementation calls embed_texts with single item.
        Override for provider-specific optimization.

        Args:
            text: Text string to embed

        Returns:
            numpy array of shape (embedding_dim,)
        """
        embeddings = self.embed_texts([text])
        return embeddings[0] if len(embeddings) > 0 else np.array([])

    @property
    def provider_name(self) -> str:
        """Return the provider name (e.g., 'openai', 'gemini')"""
        return self.__class__.__name__.replace('EmbeddingService', '').lower()
