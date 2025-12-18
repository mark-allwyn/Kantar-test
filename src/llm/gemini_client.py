"""
Google Gemini LLM Client

Wrapper for Google Gemini API to generate synthetic respondent answers.
"""

from typing import Optional
import time
import os
import google.generativeai as genai
from .base import BaseLLMClient


class GeminiLLMClient(BaseLLMClient):
    """Google Gemini client for generating LLM responses"""

    def __init__(self,
                 model: str = "gemini-2.0-flash-exp",
                 api_key: Optional[str] = None,
                 temperature: float = 0.5,
                 max_tokens: int = 500):
        """
        Initialize the Gemini LLM client.

        Args:
            model: Gemini model ID (default: gemini-2.0-flash-exp)
                   Options: gemini-2.0-flash-exp, gemini-1.5-pro, gemini-1.5-flash
            api_key: Google API key (if None, uses GEMINI_API_KEY or GOOGLE_API_KEY env var)
            temperature: Sampling temperature (default: 0.5 per paper)
            max_tokens: Maximum tokens in response
        """
        super().__init__(model, api_key, temperature, max_tokens)

        # Get API key from environment
        self.api_key = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError(
                "Google API key must be provided or set in GEMINI_API_KEY or GOOGLE_API_KEY env var"
            )

        # Configure Gemini
        genai.configure(api_key=self.api_key)

        # Create generative model
        # Gemini safety settings - minimal filtering for synthetic data generation
        safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_NONE"
            },
        ]

        # Generation config
        generation_config = {
            "temperature": self.temperature,
            "top_p": 0.9,  # As mentioned in the paper
            "max_output_tokens": self.max_tokens,
        }

        self.client = genai.GenerativeModel(
            model_name=model,
            safety_settings=safety_settings,
            generation_config=generation_config
        )

    def generate_response(self,
                         system_prompt: str,
                         user_prompt: str,
                         temperature: Optional[float] = None) -> str:
        """
        Generate a response from Gemini.

        Args:
            system_prompt: System message (persona conditioning)
            user_prompt: User message (question)
            temperature: Override default temperature

        Returns:
            Generated response text
        """
        # Combine system and user prompts for Gemini
        # Gemini uses system_instruction in model config, but we can also prepend
        combined_prompt = f"{system_prompt}\n\n{user_prompt}"

        # Override temperature if provided
        if temperature is not None:
            generation_config = {
                "temperature": temperature,
                "top_p": 0.9,
                "max_output_tokens": self.max_tokens,
            }
            # Create temporary model with custom temperature
            temp_model = genai.GenerativeModel(
                model_name=self.model,
                safety_settings=self.client._safety_settings,
                generation_config=generation_config
            )
            client = temp_model
        else:
            client = self.client

        # Retry logic
        for attempt in range(self.max_retries):
            try:
                response = client.generate_content(combined_prompt)

                # Check if response was blocked
                if not response.text:
                    if hasattr(response, 'prompt_feedback'):
                        raise Exception(f"Response blocked: {response.prompt_feedback}")
                    raise Exception("Empty response from Gemini")

                return response.text.strip()

            except Exception as e:
                if attempt < self.max_retries - 1:
                    print(f"Gemini attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(self.retry_delay * (attempt + 1))
                else:
                    raise Exception(f"Failed to generate response after {self.max_retries} attempts: {e}")
