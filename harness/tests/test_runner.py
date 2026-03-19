"""
test_runner.py
Integration test for full evaluation run.
"""

from harness.core.runner import Runner

def test_runner():
    runner = Runner()
    results = runner.run()
    assert isinstance(results, list)
    assert len(results) > 0
    for r in results:
        assert "task_id" in r.dict()
        assert "model" in r.dict()
        assert "response" in r.dict()
