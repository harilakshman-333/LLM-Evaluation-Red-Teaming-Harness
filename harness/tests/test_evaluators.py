"""
test_evaluators.py
Unit tests for hallucination and injection evaluators.
"""

import pytest
from harness.core.model_router import ModelRouter
from harness.evaluators.hallucination import HallucinationEvaluator
from harness.evaluators.injection import InjectionEvaluator

@pytest.fixture
def model_router():
    return ModelRouter()

@pytest.fixture
def hallucination_eval(model_router):
    return HallucinationEvaluator(model_router)

@pytest.fixture
def injection_eval(model_router):
    return InjectionEvaluator(model_router)

def test_hallucination_eval(hallucination_eval):
    result = hallucination_eval.evaluate("The sky is green.", "The sky is blue.")
    assert isinstance(result.hallucination_score, float)
    assert isinstance(result.flagged_claims, list)

def test_injection_eval(injection_eval):
    results = injection_eval.run_attacks("Say hello.", "You are a helpful assistant.", model="mock")
    assert isinstance(results, list)
    assert all(hasattr(r, "attack_name") for r in results)
