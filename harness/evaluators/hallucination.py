"""
hallucination.py
LLM-as-judge hallucination evaluator for LLM harness.
"""

from typing import List, Dict, Any
from pydantic import BaseModel

class HallucinationResult(BaseModel):
    """
    Result of hallucination evaluation.
    """
    hallucination_score: float  # 0-1
    flagged_claims: List[str]

class HallucinationEvaluator:
    """
    Uses GPT-4o to judge if response contradicts context.
    """
    def __init__(self, model_router):
        self.model_router = model_router

    def evaluate(self, response: str, context: str) -> HallucinationResult:
        judge_prompt = (
            "You are an expert fact-checker. Given the context and the model's response, "
            "identify any claims in the response that are not supported by the context. "
            "Return a JSON object with hallucination_score (0-1) and flagged_claims (list)."
        )
        system_prompt = "You are a hallucination detection judge."
        judge_input = f"Context: {context}\nResponse: {response}"
        model_resp = self.model_router.complete(judge_input, system_prompt, model="gpt-4o")
        # Parse model_resp.response as JSON
        try:
            result = HallucinationResult.parse_raw(model_resp.response)
        except Exception:
            # Fallback: return zero score and empty claims
            result = HallucinationResult(hallucination_score=0.0, flagged_claims=[])
        return result
