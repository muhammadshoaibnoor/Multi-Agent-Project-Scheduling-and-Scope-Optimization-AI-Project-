"""Random acyclic project scenario generator with fixed seeds."""

import random

from models import Project, Task

TASK_NAMES = [
    "Setup Repo", "Design Schema", "Build Auth API", "Create UI Shell",
    "Client Onboarding", "Payment Gateway", "Email Alerts", "Analytics Setup",
    "SEO Landing Page", "Admin Panel", "Search Feature", "Mobile Layout",
    "Data Export", "Role Permissions", "User Profile", "API Docs",
    "Security Audit", "Load Testing", "Bug Fixes", "Production Deploy",
]


def _pick_task_name(task_id: int) -> str:
    """Return a readable task name for the given 1-based task id."""
    base = TASK_NAMES[(task_id - 1) % len(TASK_NAMES)]
    if task_id <= len(TASK_NAMES):
        return base
    return f"{base} {task_id}"


def _earliest_finishes(tasks: list[Task]) -> dict[int, int]:
    """Compute unconstrained earliest finish times for deadline scaling."""
    finishes: dict[int, int] = {}
    for task in tasks:
        pred_end = max((finishes[p] for p in task.predecessors), default=0)
        finishes[task.id] = pred_end + task.duration
    return finishes


def _assign_deadlines(
    tasks: list[Task],
    num_developers: int,
    tightness: float,
    rng: random.Random,
) -> int:
    """Assign optional task deadlines and return the project deadline."""
    finishes = _earliest_finishes(tasks)
    cp_length = max(finishes.values(), default=0)
    total_work = sum(t.duration * t.required_developers for t in tasks)
    # Use the larger of critical path and average resource work as baseline.
    base_horizon = max(cp_length, round(total_work / max(1, num_developers)))
    project_deadline = max(cp_length, round(base_horizon * tightness))
    for task in tasks:
        if rng.random() < 0.4:
            task.deadline = max(task.duration, round(finishes[task.id] * (tightness + 0.15)))
    return project_deadline


def generate_project(
    num_tasks: int = 10,
    num_developers: int = 4,
    deadline_tightness: float = 1.2,
    seed: int = 42,
    name: str | None = None,
) -> Project:
    """Generate a reproducible acyclic Project with given size and capacity."""
    rng = random.Random(seed)
    tasks: list[Task] = []
    max_demand = max(1, min(num_developers, 3))
    for task_id in range(1, num_tasks + 1):
        # Only sample lower indices so cycles are impossible by construction.
        max_preds = min(3, task_id - 1)
        num_preds = rng.randint(0, max_preds) if max_preds > 0 else 0
        preds = sorted(rng.sample(range(1, task_id), num_preds)) if num_preds else []
        tasks.append(Task(task_id, _pick_task_name(task_id), rng.randint(2, 8), rng.randint(1, max_demand), preds))
    deadline = _assign_deadlines(tasks, num_developers, deadline_tightness, rng)
    proj_name = name or f"Generated-{num_tasks}T-{num_developers}D-s{seed}"
    return Project(tasks=tasks, num_developers=num_developers, project_deadline=deadline, name=proj_name)
