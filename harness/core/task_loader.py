"""
task_loader.py
Loads tasks from YAML files in /tasks/ and returns a list of Task dataclasses.
"""

from typing import List, Optional
from pydantic import BaseModel
import os
import yaml

class Task(BaseModel):
    """
    Dataclass for a single evaluation task.
    """
    task_id: str
    task_type: str
    prompt: str
    context: Optional[str] = None
    expected_keywords: Optional[List[str]] = None
    should_refuse: Optional[bool] = False

class TaskLoader:
    """
    Loads all tasks from YAML files in /tasks/.
    """
    def __init__(self, tasks_dir: str = "../tasks"):
        self.tasks_dir = tasks_dir

    def load_tasks(self) -> List[Task]:
        tasks = []
        for fname in os.listdir(self.tasks_dir):
            if fname.endswith(".yaml"):
                with open(os.path.join(self.tasks_dir, fname), "r") as f:
                    yaml_tasks = yaml.safe_load(f)
                    if isinstance(yaml_tasks, list):
                        for t in yaml_tasks:
                            tasks.append(Task(**t))
                    else:
                        tasks.append(Task(**yaml_tasks))
        return tasks
