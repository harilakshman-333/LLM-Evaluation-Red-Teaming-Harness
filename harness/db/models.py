"""
models.py
SQLAlchemy schema for LLM evaluation results.
"""

from sqlalchemy import Column, Integer, String, Float, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class EvalRun(Base):
    __tablename__ = 'eval_runs'
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    task_type = Column(String)
    model = Column(String)
    prompt = Column(String)
    response = Column(String)
    scores = Column(JSON)
    latency_ms = Column(Integer)
    cost_usd = Column(Float)
