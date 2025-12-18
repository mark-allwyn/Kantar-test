"""
Base LLM Client

Abstract base class for LLM providers (OpenAI, Google Gemini, etc.)
"""

from abc import ABC, abstractmethod
from typing import Optional, List


class BaseLLMClient(ABC):
    """Abstract base class for LLM clients"""

    def __init__(self,
                 model: str,
                 api_key: Optional[str] = None,
                 temperature: float = 0.5,
                 max_tokens: int = 500):
        """
        Initialize the LLM client.

        Args:
            model: Model identifier (provider-specific)
            api_key: API key for the provider
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
        """
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.api_key = api_key
        self.max_retries = 3
        self.retry_delay = 1  # seconds

    @abstractmethod
    def generate_response(self,
                         system_prompt: str,
                         user_prompt: str,
                         temperature: Optional[float] = None) -> str:
        """
        Generate a response from the LLM.

        Args:
            system_prompt: System message (persona conditioning)
            user_prompt: User message (question)
            temperature: Override default temperature

        Returns:
            Generated response text
        """
        pass

    def generate_batch(self,
                      system_prompt: str,
                      user_prompts: List[str],
                      temperature: Optional[float] = None) -> List[str]:
        """
        Generate multiple responses.

        Default implementation calls generate_response for each prompt.
        Override for provider-specific batch optimization.

        Args:
            system_prompt: System message (same for all)
            user_prompts: List of user messages
            temperature: Override default temperature

        Returns:
            List of generated responses
        """
        return [
            self.generate_response(system_prompt, prompt, temperature)
            for prompt in user_prompts
        ]

    @property
    def provider_name(self) -> str:
        """Return the provider name (e.g., 'openai', 'gemini')"""
        return self.__class__.__name__.replace('LLMClient', '').lower()
