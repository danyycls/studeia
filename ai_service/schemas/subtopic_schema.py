"""Schemas for subtopic content generation."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

AnswerOption = Literal["A", "B", "C", "D"]


class QuestionOptions(BaseModel):
    """Multiple-choice options."""

    A: str = Field(..., min_length=1)
    B: str = Field(..., min_length=1)
    C: str = Field(..., min_length=1)
    D: str = Field(..., min_length=1)

    @field_validator("A", "B", "C", "D")
    @classmethod
    def validate_option(cls, value: str) -> str:
        """Ensure option text is not blank."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("option text must not be blank")
        return normalized_value


class QuestionSchema(BaseModel):
    """Question payload."""

    question: str = Field(..., min_length=10)
    options: QuestionOptions
    correct_answer: AnswerOption
    explanation: str = Field(..., min_length=10)

    @field_validator("question", "explanation")
    @classmethod
    def validate_text(cls, value: str) -> str:
        """Ensure text fields are not blank."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("text fields must not be blank")
        return normalized_value

    @model_validator(mode="after")
    def validate_correct_answer(self) -> "QuestionSchema":
        """Ensure correct answer points to an existing option."""
        if getattr(self.options, self.correct_answer, None) is None:
            raise ValueError("correct_answer must reference an existing option")
        return self


class SubtopicRequest(BaseModel):
    """Input payload for subtopic content generation."""

    topic: str = Field(..., min_length=1)
    subtopic: str = Field(..., min_length=1)

    @field_validator("topic", "subtopic")
    @classmethod
    def validate_value(cls, value: str) -> str:
        """Ensure field is not blank."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("field must not be blank")
        return normalized_value


class SubtopicContentSchema(BaseModel):
    """Generated content for a subtopic."""

    summary: str = Field(..., min_length=20)
    question: QuestionSchema

    @field_validator("summary")
    @classmethod
    def validate_summary(cls, value: str) -> str:
        """Ensure summary is not blank."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("summary must not be blank")
        return normalized_value
