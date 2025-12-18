"""
Google Gemini Embedding Service

Wrapper for Google Gemini text embedding models.
"""

from typing import List, Optional
import numpy as np
import google.generativeai as genai
import time
import os
from .base_embeddings import BaseEmbeddingService


class GeminiEmbeddingService(BaseEmbeddingService):
    """Google Gemini embedding service for generating text embeddings"""

    def __init__(self, model_id: str = "text-embedding-004", api_key: Optional[str] = None):
        """
        Initialize the Gemini embedding service.

        Args:
            model_id: Gemini embedding model ID (default: text-embedding-004)
                     Options: text-embedding-004, text-multilingual-embedding-002
            api_key: Google API key (if None, uses GEMINI_API_KEY or GOOGLE_API_KEY env var)
        """
        super().__init__(model_id, api_key)

        # Get API key from environment
        self.api_key = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError(
                "Google API key must be provided or set in GEMINI_API_KEY or GOOGLE_API_KEY env var"
            )

        # Configure Gemini
        genai.configure(api_key=self.api_key)

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        """
        Generate embeddings for a list of texts using Gemini.

        Args:
            texts: List of text strings to embed

        Returns:
            numpy array of shape (n_texts, embedding_dim)
        """
        if not texts:
            return np.array([])

        # Clean texts (remove empty strings, strip whitespace)
        cleaned_texts = [str(text).strip() for text in texts if text]

        if not cleaned_texts:
            return np.array([])

        # Call Gemini API with retry logic
        for attempt in range(self.max_retries):
            try:
                # Gemini embedding API expects content dict for each text
                # Use embedding mode for generating embeddings
                embeddings = []

                for text in cleaned_texts:
                    result = genai.embed_content(
                        model=f"models/{self.model_id}",
                        content=text,
                        task_type="SEMANTIC_SIMILARITY",  # Best for comparing responses
                    )
                    embeddings.append(result['embedding'])

                return np.array(embeddings)

            except Exception as e:
                if attempt < self.max_retries - 1:
                    print(f"Gemini embedding attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(self.retry_delay * (attempt + 1))
                else:
                    raise Exception(f"Failed to generate Gemini embeddings after {self.max_retries} attempts: {e}")

    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of embeddings for this model.

        Returns:
            Embedding dimension
        """
        # Known dimensions for Gemini models
        dimensions = {
            "text-embedding-004": 768,                    # Latest Gemini embedding model
            "text-multilingual-embedding-002": 768,        # Multilingual support
            "embedding-001": 768,                          # Legacy model
        }

        return dimensions.get(self.model_id, 768)  # Default to 768
