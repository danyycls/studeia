package handler

import (
	"net/http"

	"github.com/go-playground/validator/v10"
	"github.com/labstack/echo/v4"

	"backend/internal/domain"
	"backend/internal/service"
)

type HTTPHandler struct {
	studyService service.StudyService
	validator    *validator.Validate
}

type errorResponse struct {
	Message string `json:"message"`
}

func NewHTTPHandler(studyService service.StudyService) *HTTPHandler {
	return &HTTPHandler{
		studyService: studyService,
		validator:    validator.New(),
	}
}

func (h *HTTPHandler) RegisterRoutes(e *echo.Echo) {
	e.GET("/health", h.HealthCheck)
	e.POST("/study-plan", h.GenerateStudyPlan)
	e.POST("/subtopic", h.GenerateSubtopic)
}

func (h *HTTPHandler) HealthCheck(c echo.Context) error {
	return c.JSON(http.StatusOK, map[string]string{
		"status":  "ok",
		"service": "backend",
	})
}

func (h *HTTPHandler) GenerateStudyPlan(c echo.Context) error {
	var request domain.GenerateStudyPlanRequest

	if err := c.Bind(&request); err != nil {
		return c.JSON(http.StatusBadRequest, errorResponse{
			Message: "invalid request body",
		})
	}

	if err := h.validator.Struct(request); err != nil {
		return c.JSON(http.StatusBadRequest, errorResponse{
			Message: err.Error(),
		})
	}

	response, err := h.studyService.GenerateStudyPlan(c.Request().Context(), request)
	if err != nil {
		return c.JSON(http.StatusBadGateway, errorResponse{
			Message: err.Error(),
		})
	}

	return c.JSON(http.StatusOK, response)
}

func (h *HTTPHandler) GenerateSubtopic(c echo.Context) error {
	var request domain.GenerateSubtopicRequest

	if err := c.Bind(&request); err != nil {
		return c.JSON(http.StatusBadRequest, errorResponse{
			Message: "invalid request body",
		})
	}

	if err := h.validator.Struct(request); err != nil {
		return c.JSON(http.StatusBadRequest, errorResponse{
			Message: err.Error(),
		})
	}

	response, err := h.studyService.GenerateSubtopic(c.Request().Context(), request)
	if err != nil {
		return c.JSON(http.StatusBadGateway, errorResponse{
			Message: err.Error(),
		})
	}

	return c.JSON(http.StatusOK, response)
}
