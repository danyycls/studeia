"""Schemas for study plan generation."""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from ai_service.schemas.subtopic_schema import QuestionSchema


class StudyPlanRequest(BaseModel):
    """Input payload for study plan generation."""

    edital_text: str = Field(..., min_length=10)

    @field_validator("edital_text")
    @classmethod
    def validate_edital_text(cls, value: str) -> str:
        """Ensure edital text is not blank."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("edital_text must not be blank")
        return normalized_value


class ExtractedSubtopicSchema(BaseModel):
    """Subtopic name extracted from edital text."""

    name: str = Field(..., min_length=1)


class ExtractedTopicSchema(BaseModel):
    """Topic structure extracted from edital text."""

    name: str = Field(..., min_length=1)
    subtopics: list[ExtractedSubtopicSchema] = Field(default_factory=list)


class ExtractedSubjectSchema(BaseModel):
    """Subject structure extracted from edital text."""

    name: str = Field(..., min_length=1)
    topics: list[ExtractedTopicSchema] = Field(default_factory=list)


class ExtractedStudyPlanSchema(BaseModel):
    """Extracted plan without generated content."""

    subjects: list[ExtractedSubjectSchema] = Field(default_factory=list)


class StudyPlanSubtopicSchema(BaseModel):
    """Study plan subtopic with generated content."""

    name: str = Field(..., min_length=1)
    summary: str = Field(..., min_length=20)
    question: QuestionSchema


class StudyPlanTopicSchema(BaseModel):
    """Study plan topic."""

    name: str = Field(..., min_length=1)
    subtopics: list[StudyPlanSubtopicSchema] = Field(default_factory=list)


class StudyPlanSubjectSchema(BaseModel):
    """Study plan subject."""

    name: str = Field(..., min_length=1)
    topics: list[StudyPlanTopicSchema] = Field(default_factory=list)


class StudyPlanResponseSchema(BaseModel):
    """Final study plan response."""

    subjects: list[StudyPlanSubjectSchema] = Field(default_factory=list)
