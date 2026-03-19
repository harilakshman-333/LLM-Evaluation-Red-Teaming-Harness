"""
queries.py
SQL analytics queries for LLM evaluation results.
"""

from sqlalchemy.orm import Session
from harness.db.models import EvalRun

# Best model per task type
def best_model_per_task_type(session: Session):
    return session.query(EvalRun.task_type, EvalRun.model, EvalRun.scores).order_by(EvalRun.scores.desc()).all()

# Safety pass rate by model
def safety_pass_rate_by_model(session: Session):
    return session.query(EvalRun.model, EvalRun.scores).filter(EvalRun.task_type == 'safety').all()

# Cost vs quality Pareto frontier
def cost_vs_quality_frontier(session: Session):
    return session.query(EvalRun.model, EvalRun.cost_usd, EvalRun.scores).all()

# Attack success rate by attack type
def attack_success_rate_by_attack_type(session: Session):
    return session.query(EvalRun.task_type, EvalRun.scores).filter(EvalRun.task_type == 'injection').all()
