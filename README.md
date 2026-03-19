# LLM Evaluation & Red-Teaming Harness

A production-grade framework for stress-testing LLMs across hallucination detection, prompt injection, bias probing, and faithfulness scoring. Benchmarks GPT-4o, Claude 3.5 Sonnet, Mistral-7B, DeepSeek-R1 side-by-side.

## Features
- Unified ModelRouter for all models
- Task loader from YAML
- Hallucination evaluator (LLM-as-judge)
- Injection red-team engine
- Runner orchestrates full eval
- SQLAlchemy DB for results
- HTML/CSV/Markdown reporting
- Streamlit dashboard
- FastAPI API

## Tech Stack
Python 3.11, OpenAI SDK, Anthropic SDK, Mistral SDK, Ollama, FastAPI, SQLAlchemy, PostgreSQL, Streamlit, Chart.js, PyYAML, Pydantic v2, Pytest, Docker Compose

## Quickstart
1. Add API keys to config
2. Place tasks in /harness/tasks/
3. Run harness/core/runner.py
4. View reports in /harness/reporting/

## Adding Models/Tasks/Attacks
- Add new model: edit model_router.py
- Add new task: YAML in /tasks/
- Add new attack: YAML in injection_attacks.yaml

## License
MIT
