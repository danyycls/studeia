"""Use case for extracting subjects, topics, and subtopics."""

from __future__ import annotations

import json
import logging

from ai_service.prompts.study_plan_prompt import build_study_plan_prompt
from ai_service.schemas.study_plan_schema import ExtractedStudyPlanSchema
from ai_service.services.llm_service import LlmService, LlmServiceError

logger = logging.getLogger(__name__)


class ExtractTopicsUseCase:
    """Extract a study structure from edital text."""

    def __init__(self, llm_service: LlmService) -> None:
        self._llm_service = llm_service

    def execute(self, edital_text: str) -> ExtractedStudyPlanSchema:
        """Extract subjects, topics, and subtopics from edital text."""
        prompt = build_study_plan_prompt(edital_text=edital_text)
        response_text = self._llm_service.generate_text(prompt)
        logger.info("Received raw study plan extraction response with %s characters", len(response_text))
        response_payload = self._load_json(response_text)
        return ExtractedStudyPlanSchema.model_validate(response_payload)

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
                logger.error("Failed to parse study plan JSON. Raw response: %s", cleaned_text[:2000])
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
