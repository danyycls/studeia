package config

import (
	"log"
	"os"

	"github.com/joho/godotenv"
)

type Config struct {
	AIServiceURL string
}

func Load() Config {
	loadEnvFile()

	return Config{
		AIServiceURL: getEnv("AI_SERVICE_URL", "http://127.0.0.1:8000"),
	}
}

func loadEnvFile() {
	if err := godotenv.Load(); err != nil {
		log.Printf("warning: could not load .env file: %v", err)
	}
}

func getEnv(key string, fallback string) string {
	value := os.Getenv(key)
	if value == "" {
		return fallback
	}

	return value
}
