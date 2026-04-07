package client

import (
	"bytes"
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"strings"
	"time"

	"backend/internal/config"
	"backend/internal/domain"
)

type AIClient interface {
	GenerateStudyPlan(ctx context.Context, request domain.GenerateStudyPlanRequest) (domain.StudyPlanResponse, error)
	GenerateSubtopic(ctx context.Context, request domain.GenerateSubtopicRequest) (domain.SubtopicContentResponse, error)
}

type aiClient struct {
	baseURL    string
	httpClient *http.Client
}

func NewAIClient(cfg config.Config) AIClient {
	return &aiClient{
		baseURL: strings.TrimRight(cfg.AIServiceURL, "/"),
		httpClient: &http.Client{
			Timeout: 10 * time.Minute,
		},
	}
}

func (c *aiClient) GenerateStudyPlan(
	ctx context.Context,
	request domain.GenerateStudyPlanRequest,
) (domain.StudyPlanResponse, error) {
	var response domain.StudyPlanResponse

	err := c.post(ctx, "/study-plan", request, &response)
	if err != nil {
		return domain.StudyPlanResponse{}, err
	}

	return response, nil
}

func (c *aiClient) GenerateSubtopic(
	ctx context.Context,
	request domain.GenerateSubtopicRequest,
) (domain.SubtopicContentResponse, error) {
	var response domain.SubtopicContentResponse

	err := c.post(ctx, "/subtopic", request, &response)
	if err != nil {
		return domain.SubtopicContentResponse{}, err
	}

	return response, nil
}

func (c *aiClient) post(ctx context.Context, path string, payload any, target any) error {
	body, err := json.Marshal(payload)
	if err != nil {
		return fmt.Errorf("marshal request body: %w", err)
	}

	request, err := http.NewRequestWithContext(
		ctx,
		http.MethodPost,
		c.baseURL+path,
		bytes.NewReader(body),
	)
	if err != nil {
		return fmt.Errorf("build request: %w", err)
	}

	request.Header.Set("Content-Type", "application/json")

	response, err := c.httpClient.Do(request)
	if err != nil {
		return fmt.Errorf("send request to ai service: %w", err)
	}
	defer response.Body.Close()

	responseBody, err := io.ReadAll(response.Body)
	if err != nil {
		return fmt.Errorf("read ai service response: %w", err)
	}

	if response.StatusCode >= http.StatusBadRequest {
		return fmt.Errorf("ai service returned status %d: %s", response.StatusCode, string(responseBody))
	}

	if err := json.Unmarshal(responseBody, target); err != nil {
		return fmt.Errorf("decode ai service response: %w", err)
	}

	return nil
}
