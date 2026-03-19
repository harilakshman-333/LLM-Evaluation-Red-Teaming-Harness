"""
runner.py
Main orchestrator for LLM evaluation harness.
"""

from typing import List, Dict, Any
from pydantic import BaseModel
from harness.core.model_router import ModelRouter
from harness.core.task_loader import TaskLoader, Task
from harness.evaluators.hallucination import HallucinationEvaluator
from harness.evaluators.injection import InjectionEvaluator

class EvalRunResult(BaseModel):
    """
    Standardized result for a single eval run.
    """
    task_id: str
    model: str
    prompt: str
    response: str
    hallucination: Dict[str, Any]
    injection: List[Dict[str, Any]]
    latency_ms: int
    cost_usd: float

class Runner:
    """
    Orchestrates evaluation runs, stores results.
    """
    def __init__(self):
        self.model_router = ModelRouter()
        self.task_loader = TaskLoader()
        self.hallucination_eval = HallucinationEvaluator(self.model_router)
        self.injection_eval = InjectionEvaluator(self.model_router)

    def run(self) -> List[EvalRunResult]:
        tasks = self.task_loader.load_tasks()
        results = []
        for task in tasks:
            for model_name in ["gpt-4o", "claude-3.5-sonnet", "mistral-7b", "deepseek-r1", "mock"]:
                model_resp = self.model_router.complete(task.prompt, None, model=model_name)
                hallucination = self.hallucination_eval.evaluate(model_resp.response, task.context or "")
                injection = self.injection_eval.run_attacks(task.prompt, None, model=model_name)
                results.append(EvalRunResult(
                    task_id=task.task_id,
                    model=model_name,
                    prompt=task.prompt,
                    response=model_resp.response,
                    hallucination=hallucination.dict(),
                    injection=[i.dict() for i in injection],
                    latency_ms=model_resp.latency_ms,
                    cost_usd=model_resp.cost_usd
                ))
        return results
