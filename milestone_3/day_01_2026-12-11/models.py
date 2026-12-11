"""Core data structures for projects, tasks, and schedules."""

from dataclasses import dataclass, field


@dataclass
class Task:
    """Represent one project task with resource and precedence needs."""

    id: int
    name: str
    duration: int
    required_developers: int
    predecessors: list[int] = field(default_factory=list)
    deadline: int | None = None


@dataclass
class Project:
    """Represent a multi-task project with developer capacity and deadline."""

    tasks: list[Task]
    num_developers: int
    project_deadline: int
    name: str = "Project"


# Map each task id to its integer start day.
Schedule = dict[int, int]


def get_task_map(project: Project) -> dict[int, Task]:
    """Return a dictionary mapping task ids to Task objects."""
    return {task.id: task for task in project.tasks}


def get_finish_time(task: Task, start_time: int) -> int:
    """Return the finish day for a task given its start day."""
    return start_time + task.duration
