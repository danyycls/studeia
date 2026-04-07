"""Generic LLM service."""

from __future__ import annotations

import json
from typing import Any

import httpx

from ai_service.config.settings import Settings


class LlmServiceError(Exception):
    """Raised when the LLM service cannot fulfill a request."""


class LlmService:
    """Generic service for text generation with multiple providers."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def generate_text(self, prompt: str) -> str:
        """Generate raw text from the configured LLM provider."""
        provider = self._settings.llm_provider.strip().lower()
        if provider == "ollama":
            return self._generate_with_ollama(prompt)
        return self._generate_with_openai_compatible(prompt)

    def _generate_with_ollama(self, prompt: str) -> str:
        """Call the Ollama generate endpoint."""
        payload = {
            "model": self._settings.llm_model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": self._settings.llm_temperature},
        }

        try:
            with httpx.Client(timeout=self._settings.llm_timeout_seconds) as client:
                response = client.post(f"{self._settings.llm_base_url}/api/generate", json=payload)
                response.raise_for_status()
                data = response.json()
        except httpx.ConnectError as error:
            raise LlmServiceError(
                f"Could not connect to the configured LLM provider at "
                f"{self._settings.llm_base_url}. Make sure the service is running "
                f"and LLM_PROVIDER is set correctly."
            ) from error
        except httpx.HTTPStatusError as error:
            raise LlmServiceError(
                f"LLM provider returned HTTP {error.response.status_code}: {error.response.text}"
            ) from error

        generated_text = data.get("response", "")
        if not isinstance(generated_text, str) or not generated_text.strip():
            raise LlmServiceError("LLM provider returned an empty response")
        return generated_text.strip()

    def _generate_with_openai_compatible(self, prompt: str) -> str:
        """Call a generic OpenAI-compatible chat completions endpoint."""
        headers = {"Content-Type": "application/json"}
        if self._settings.llm_api_key:
            headers["Authorization"] = f"Bearer {self._settings.llm_api_key}"

        payload: dict[str, Any] = {
            "model": self._settings.llm_model,
            "temperature": self._settings.llm_temperature,
            "messages": [{"role": "user", "content": prompt}],
        }

        try:
            with httpx.Client(timeout=self._settings.llm_timeout_seconds) as client:
                response = client.post(
                    f"{self._settings.llm_base_url}/v1/chat/completions",
                    headers=headers,
                    json=payload,
                )
                response.raise_for_status()
                data = response.json()
        except httpx.ConnectError as error:
            raise LlmServiceError(
                f"Could not connect to the configured LLM provider at "
                f"{self._settings.llm_base_url}. Make sure the service is running "
                f"and LLM_PROVIDER is set correctly."
            ) from error
        except httpx.HTTPStatusError as error:
            raise LlmServiceError(
                f"LLM provider returned HTTP {error.response.status_code}: {error.response.text}"
            ) from error

        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as error:
            raise LlmServiceError(
                f"Invalid LLM response payload: {json.dumps(data, ensure_ascii=True)}"
            ) from error

        if not isinstance(content, str) or not content.strip():
            raise LlmServiceError("LLM provider returned an empty response")
        return content.strip()
