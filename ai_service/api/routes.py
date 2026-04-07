"""HTTP routes."""

from __future__ import annotations

import logging
from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException, status

from ai_service.application.generate_study_plan import GenerateStudyPlanApplication
from ai_service.application.generate_subtopic_content import (
    GenerateSubtopicContentApplication,
)
from ai_service.config.settings import get_settings
from ai_service.schemas.study_plan_schema import StudyPlanRequest, StudyPlanResponseSchema
from ai_service.schemas.subtopic_schema import SubtopicContentSchema, SubtopicRequest
from ai_service.services.llm_service import LlmService, LlmServiceError
from ai_service.use_cases.extract_topics import ExtractTopicsUseCase
from ai_service.use_cases.generate_subtopic_content import GenerateSubtopicContentUseCase

router = APIRouter()
logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def get_llm_service() -> LlmService:
    """Return a cached LLM service instance."""
    return LlmService(settings=get_settings())


def get_generate_study_plan_application(
    llm_service: LlmService = Depends(get_llm_service),
) -> GenerateStudyPlanApplication:
    """Build the study plan application service."""
    extract_topics_use_case = ExtractTopicsUseCase(llm_service=llm_service)
    generate_subtopic_content_use_case = GenerateSubtopicContentUseCase(llm_service=llm_service)
    return GenerateStudyPlanApplication(
        extract_topics_use_case=extract_topics_use_case,
        generate_subtopic_content_use_case=generate_subtopic_content_use_case,
    )


def get_generate_subtopic_content_application(
    llm_service: LlmService = Depends(get_llm_service),
) -> GenerateSubtopicContentApplication:
    """Build the subtopic content application service."""
    generate_subtopic_content_use_case = GenerateSubtopicContentUseCase(llm_service=llm_service)
    return GenerateSubtopicContentApplication(
        generate_subtopic_content_use_case=generate_subtopic_content_use_case
    )


@router.get("/health")
def health_check() -> dict[str, str]:
    """Return the service health status."""
    return {"status": "ok", "service": "ai_service"}


@router.post("/study-plan", response_model=StudyPlanResponseSchema)
def generate_study_plan(
    request: StudyPlanRequest,
    application: GenerateStudyPlanApplication = Depends(get_generate_study_plan_application),
) -> StudyPlanResponseSchema:
    """Generate a structured study plan from edital text."""
    logger.info("Received study plan generation request")
    try:
        response = application.execute(edital_text=request.edital_text)
        logger.info("Study plan generated successfully")
        return response
    except LlmServiceError as error:
        logger.exception("Study plan generation failed due to LLM service error")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error


@router.post("/subtopic", response_model=SubtopicContentSchema)
def generate_subtopic_content(
    request: SubtopicRequest,
    application: GenerateSubtopicContentApplication = Depends(
        get_generate_subtopic_content_application
    ),
) -> SubtopicContentSchema:
    """Generate summary and question for a topic and subtopic."""
    logger.info(
        "Received subtopic content generation request for topic='%s' and subtopic='%s'",
        request.topic,
        request.subtopic,
    )
    try:
        response = application.execute(topic=request.topic, subtopic=request.subtopic)
        logger.info(
            "Subtopic content generated successfully for topic='%s' and subtopic='%s'",
            request.topic,
            request.subtopic,
        )
        return response
    except LlmServiceError as error:
        logger.exception(
            "Subtopic content generation failed due to LLM service error for topic='%s' and subtopic='%s'",
            request.topic,
            request.subtopic,
        )
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error
