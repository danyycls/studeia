"""Prompt builder for subtopic content generation."""

from __future__ import annotations


def build_subtopic_content_prompt(topic: str, subtopic: str) -> str:
    """Build the prompt for summary and question generation."""
    return f"""
You are a specialist in Brazilian public exams and educational content creation.
Generate study material for the provided topic and subtopic.

Rules:
- All generated content must be written in Portuguese from Brazil.
- Return only valid JSON.
- Do not use markdown fences.
- The summary must be concise, didactic, and useful for revision.
- The question must be objective and have exactly 4 alternatives.
- Only one alternative can be correct.
- The explanation must justify why the correct answer is right.

Use exactly this JSON structure:
{{
  "summary": "string em português",
  "question": {{
    "question": "string em português",
    "options": {{
      "A": "string",
      "B": "string",
      "C": "string",
      "D": "string"
    }},
    "correct_answer": "A",
    "explanation": "string em português"
  }}
}}

Topic: {topic}
Subtopic: {subtopic}
""".strip()
