package service

import (
	"context"

	"backend/internal/client"
	"backend/internal/domain"
)

type StudyService interface {
	GenerateStudyPlan(ctx context.Context, request domain.GenerateStudyPlanRequest) (domain.StudyPlanResponse, error)
	GenerateSubtopic(ctx context.Context, request domain.GenerateSubtopicRequest) (domain.SubtopicContentResponse, error)
}

type studyService struct {
	aiClient client.AIClient
}

func NewStudyService(aiClient client.AIClient) StudyService {
	return &studyService{
		aiClient: aiClient,
	}
}

func (s *studyService) GenerateStudyPlan(
	ctx context.Context,
	request domain.GenerateStudyPlanRequest,
) (domain.StudyPlanResponse, error) {
	return s.aiClient.GenerateStudyPlan(ctx, request)
}

func (s *studyService) GenerateSubtopic(
	ctx context.Context,
	request domain.GenerateSubtopicRequest,
) (domain.SubtopicContentResponse, error) {
	return s.aiClient.GenerateSubtopic(ctx, request)
}
