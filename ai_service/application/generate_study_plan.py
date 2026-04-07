"""Application service for full study plan generation."""

from __future__ import annotations

from ai_service.schemas.study_plan_schema import (
    StudyPlanResponseSchema,
    StudyPlanSubjectSchema,
    StudyPlanSubtopicSchema,
    StudyPlanTopicSchema,
)
from ai_service.use_cases.extract_topics import ExtractTopicsUseCase
from ai_service.use_cases.generate_subtopic_content import GenerateSubtopicContentUseCase


class GenerateStudyPlanApplication:
    """Orchestrate extraction and content generation for a study plan."""

    def __init__(
        self,
        extract_topics_use_case: ExtractTopicsUseCase,
        generate_subtopic_content_use_case: GenerateSubtopicContentUseCase,
    ) -> None:
        self._extract_topics_use_case = extract_topics_use_case
        self._generate_subtopic_content_use_case = generate_subtopic_content_use_case

    def execute(self, edital_text: str) -> StudyPlanResponseSchema:
        """Generate a full study plan from edital text."""
        extracted_plan = self._extract_topics_use_case.execute(edital_text=edital_text)
        subjects: list[StudyPlanSubjectSchema] = []

        for extracted_subject in extracted_plan.subjects:
            topics: list[StudyPlanTopicSchema] = []

            for extracted_topic in extracted_subject.topics:
                subtopics: list[StudyPlanSubtopicSchema] = []

                for extracted_subtopic in extracted_topic.subtopics:
                    generated_content = self._generate_subtopic_content_use_case.execute(
                        topic=extracted_topic.name,
                        subtopic=extracted_subtopic.name,
                    )
                    subtopics.append(
                        StudyPlanSubtopicSchema(
                            name=extracted_subtopic.name,
                            summary=generated_content.summary,
                            question=generated_content.question,
                        )
                    )

                topics.append(
                    StudyPlanTopicSchema(
                        name=extracted_topic.name,
                        subtopics=subtopics,
                    )
                )

            subjects.append(
                StudyPlanSubjectSchema(
                    name=extracted_subject.name,
                    topics=topics,
                )
            )

        return StudyPlanResponseSchema(subjects=subjects)
