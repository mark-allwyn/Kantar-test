"""
LLM Client Factory

Factory pattern for creating LLM clients from different providers.
"""

from typing import Optional
from .base import BaseLLMClient
from .client import LLMClient  # OpenAI
from .gemini_client import GeminiLLMClient


def create_llm_client(provider: str = "openai",
                     model: Optional[str] = None,
                     api_key: Optional[str] = None,
                     temperature: float = 0.5,
                     max_tokens: int = 500) -> BaseLLMClient:
    """
    Factory function to create LLM clients for different providers.

    Args:
        provider: Provider name ("openai" or "gemini")
        model: Model identifier (provider-specific, uses default if None)
        api_key: API key for the provider (uses env var if None)
        temperature: Sampling temperature
        max_tokens: Maximum tokens in response

    Returns:
        Initialized LLM client instance

    Raises:
        ValueError: If provider is not supported

    Examples:
        # OpenAI GPT-4o
        client = create_llm_client("openai", "gpt-4o")

        # Google Gemini 2.0 Flash
        client = create_llm_client("gemini", "gemini-2.0-flash-exp")

        # Use defaults
        client = create_llm_client("openai")  # Uses gpt-4o
    """
    provider = provider.lower()

    if provider == "openai":
        default_model = "gpt-4o"
        return LLMClient(
            model=model or default_model,
            api_key=api_key,
            temperature=temperature,
            max_tokens=max_tokens
        )

    elif provider == "gemini":
        default_model = "gemini-2.0-flash-exp"
        return GeminiLLMClient(
            model=model or default_model,
            api_key=api_key,
            temperature=temperature,
            max_tokens=max_tokens
        )

    else:
        raise ValueError(
            f"Unsupported LLM provider: {provider}. "
            f"Supported providers: openai, gemini"
        )


# Model recommendations by provider
RECOMMENDED_MODELS = {
    "openai": [
        "gpt-4o",           # Latest, best performance
        "gpt-4o-mini",      # Faster, cheaper
        "gpt-4-turbo",      # Previous generation
    ],
    "gemini": [
        "gemini-2.0-flash-exp",    # Latest Gemini 2.0 (experimental)
        "gemini-1.5-pro",          # Most capable Gemini 1.5
        "gemini-1.5-flash",        # Faster Gemini 1.5
    ]
}


def get_recommended_models(provider: str) -> list:
    """Get list of recommended models for a provider."""
    return RECOMMENDED_MODELS.get(provider.lower(), [])
