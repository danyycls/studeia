"""Use case for generating content for one subtopic."""

from __future__ import annotations

import json
import logging

from ai_service.prompts.subtopic_content_prompt import build_subtopic_content_prompt
from ai_service.schemas.subtopic_schema import SubtopicContentSchema
from ai_service.services.llm_service import LlmService, LlmServiceError

logger = logging.getLogger(__name__)


class GenerateSubtopicContentUseCase:
    """Generate summary and question for a subtopic."""

    def __init__(self, llm_service: LlmService) -> None:
        self._llm_service = llm_service

    def execute(self, topic: str, subtopic: str) -> SubtopicContentSchema:
        """Generate structured content in a single LLM call."""
        prompt = build_subtopic_content_prompt(topic=topic, subtopic=subtopic)
        response_text = self._llm_service.generate_text(prompt)
        logger.info("Received raw subtopic content response with %s characters", len(response_text))
        response_payload = self._load_json(response_text)
        return SubtopicContentSchema.model_validate(response_payload)

    def _load_json(self, raw_text: str) -> dict:
        """Parse raw model output into JSON."""
        cleaned_text = raw_text.strip()
        if cleaned_text.startswith("```"):
            cleaned_text = cleaned_text.strip("`")
            if cleaned_text.lower().startswith("json"):
                cleaned_text = cleaned_text[4:].strip()
        try:
            return json.loads(cleaned_text)
        except json.JSONDecodeError:
            extracted_json = self._extract_json_object(cleaned_text)
            if extracted_json is None:
                logger.error("Failed to parse subtopic content JSON. Raw response: %s", cleaned_text[:2000])
                raise LlmServiceError("LLM provider returned content that is not valid JSON")
            return json.loads(extracted_json)

    def _extract_json_object(self, raw_text: str) -> str | None:
        """Extract the first complete JSON object from a text response."""
        start_index = raw_text.find("{")
        if start_index == -1:
            return None

        depth = 0
        in_string = False
        escaped = False

        for index in range(start_index, len(raw_text)):
            character = raw_text[index]

            if escaped:
                escaped = False
                continue

            if character == "\\":
                escaped = True
                continue

            if character == '"':
                in_string = not in_string
                continue

            if in_string:
                continue

            if character == "{":
                depth += 1
            elif character == "}":
                depth -= 1
                if depth == 0:
                    return raw_text[start_index : index + 1]

        return None
