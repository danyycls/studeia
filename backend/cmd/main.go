package main

import (
	"log"

	"github.com/labstack/echo/v4"
	"github.com/labstack/echo/v4/middleware"

	"backend/internal/client"
	"backend/internal/config"
	"backend/internal/handler"
	"backend/internal/service"
)

func main() {
	cfg := config.Load()

	e := echo.New()
	e.Use(middleware.Logger())
	e.Use(middleware.Recover())

	aiClient := client.NewAIClient(cfg)
	studyService := service.NewStudyService(aiClient)
	httpHandler := handler.NewHTTPHandler(studyService)

	httpHandler.RegisterRoutes(e)

	log.Fatal(e.Start(":8080"))
}
