# StudyIA

AI study assistant for generating Brazilian public exam multiple-choice questions using LangChain and Ollama.

Portuguese version: [README.md](/home/danyele/Documents/projects/studyia/README.md)

## Overview

The project generates one multiple-choice question with:

- question statement
- 4 options: `A`, `B`, `C`, `D`
- correct answer
- didactic explanation

The output is validated with Pydantic and returned as JSON.

## Tech Stack

- Python
- LangChain
- Ollama
- Pydantic

## Project Structure

```text
studyia/
├── agent/
├── config/
├── prompts/
├── schemas/
├── services/
├── tools/
├── main.py
├── requirements.txt
├── README.md
└── README.en.md
```

## Architecture Guide

### `agent/`

Contains the main application orchestration flow.

- `study_agent.py`: runs the controlled agent flow and calls the tool responsible for generating the study item.

### `config/`

Contains the central application configuration.

- `settings.py`: loads environment variables from `.env`.
- `logging.py`: configures application logging.

### `prompts/`

Contains the prompts used to instruct the model.

- `study_prompt.py`: defines the base prompt and builds the text sent to the model.

### `schemas/`

Contains validated input and output contracts.

- `study_item_schema.py`: defines the Pydantic schemas for the request and the structured question response.

### `services/`

Contains the language model integration.

- `llm_service.py`: implements the generic text generation service using the model configured in `.env`.

### `tools/`

Contains the single tool registered by the agent.

- `generate_study_item.py`: receives `topic`, `level`, and `exam_style`, calls the model, logs the flow, and validates the returned JSON.

### Root files

- `main.py`: application entry point.
- `requirements.txt`: project dependencies.
- `README.md`: Portuguese documentation.
- `README.en.md`: English documentation.

## Requirements

- Python 3.12+
- Ollama installed locally
- A local Ollama model available, such as `llama3`

## Installation

1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start Ollama in another terminal:

```bash
ollama serve
```

4. Pull the configured model:

```bash
ollama pull llama3
```

## Environment Variables

Create a `.env` file based on `.env.example`.

Example:

```env
LLM_MODEL=llama3
LLM_TEMPERATURE=0.2
LLM_BASE_URL=http://localhost:11434
LLM_TIMEOUT_SECONDS=180
LOG_LEVEL=INFO
```

## Running the Project

Run:

```bash
python main.py
```

## Example Output

```json
{
  "question": "What is the purpose of the legality principle in public administration?",
  "options": {
    "A": "To allow public agents to act freely when there is no law",
    "B": "To require public administration to act according to the law",
    "C": "To prioritize political decisions over legal rules",
    "D": "To eliminate administrative discretion in all cases"
  },
  "correct_answer": "B",
  "explanation": "The legality principle requires public administration to act according to the law. Public agents may only do what the legal system allows."
}
```

## Logging

The project uses Python's built-in `logging` module.

You can control the log level through `.env`:

```env
LOG_LEVEL=INFO
```

## Notes

- The selected model is defined by `LLM_MODEL`
- Configuration is loaded centrally by `config/settings.py`
- The current implementation supports Ollama only
- If you change `.env`, restart the application so settings are reloaded
- `__pycache__` folders are generated automatically by Python
- `__init__.py` files indicate that directories are Python packages
