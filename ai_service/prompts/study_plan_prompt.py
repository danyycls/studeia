"""Prompt builder for study plan extraction."""

from __future__ import annotations


def build_study_plan_prompt(edital_text: str) -> str:
    """Build the extraction prompt for edital parsing."""
    return f"""
You are an expert in Brazilian public exam syllabi analysis.
Extract the study structure from the edital text below.

Rules:
- Return only valid JSON.
- Do not use markdown fences.
- Keep the original subject, topic, and subtopic names in Portuguese when present.
- Organize the output into subjects, topics, and subtopics.
- Create concise names without adding explanations.
- If a subject has direct items without an explicit topic, create a topic with a suitable concise name.

Use exactly this JSON structure:
{{
  "subjects": [
    {{
      "name": "string",
      "topics": [
        {{
          "name": "string",
          "subtopics": [
            {{
              "name": "string"
            }}
          ]
        }}
      ]
    }}
  ]
}}

Edital text:
{edital_text}
""".strip()
