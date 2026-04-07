"""Application service for subtopic content generation."""

from __future__ import annotations

from ai_service.schemas.subtopic_schema import SubtopicContentSchema
from ai_service.use_cases.generate_subtopic_content import GenerateSubtopicContentUseCase


class GenerateSubtopicContentApplication:
    """Orchestrate subtopic content generation."""

    def __init__(self, generate_subtopic_content_use_case: GenerateSubtopicContentUseCase) -> None:
        self._generate_subtopic_content_use_case = generate_subtopic_content_use_case

    def execute(self, topic: str, subtopic: str) -> SubtopicContentSchema:
        """Generate content for the requested subtopic."""
        return self._generate_subtopic_content_use_case.execute(topic=topic, subtopic=subtopic)
