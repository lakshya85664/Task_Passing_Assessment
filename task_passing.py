
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Task:
    """
    Represents a structured unit of work passed between agents.
    """

    task_id: str
    sender: str
    receiver: str
    objective: str
    data: list[float]
    expected_output: str

    status: str = "created"
    result: dict[str, Any] = field(default_factory=dict)
    feedback: str = ""
    history: list[str] = field(default_factory=list)

    def log(self, message: str) -> None:
        """Record an event in the task history."""
        self.history.append(message)


def validate_task(task: Task) -> None:
    """
    Validate mandatory task fields before delegation.
    """

    if not isinstance(task, Task):
        raise TypeError("Task must be a Task instance")

    required = {
        "task_id": task.task_id,
        "sender": task.sender,
        "receiver": task.receiver,
        "objective": task.objective,
        "expected_output": task.expected_output,
    }

    missing = [
        name
        for name, value in required.items()
        if not isinstance(value, str) or not value.strip()
    ]

    if missing:
        raise ValueError(
            f"Missing required task fields: {', '.join(missing)}"
        )

    if not isinstance(task.data, list):
        raise TypeError("Task data must be a list")

    if not all(
        isinstance(value, (int, float)) and not isinstance(value, bool)
        for value in task.data
    ):
        raise ValueError("Task data must contain only numeric values")

    if not isinstance(task.result, dict):
        raise TypeError("Task result must be a dictionary")

    if not isinstance(task.history, list):
        raise TypeError("Task history must be a list")

    if task.status not in {
        "created",
        "assigned",
        "completed",
        "approved",
        "rework",
    }:
        raise ValueError(f"Invalid task status: {task.status}")


class Coordinator:
    """
    Creates tasks and transfers ownership between agents.
    """

    def create_task(self, task_id: str, data: list[float]) -> Task:
        task = Task(
            task_id=task_id,
            sender="coordinator",
            receiver="worker",
            objective="Calculate sum and average",
            data=data,
            expected_output="sum and average",
        )

        task.log("Coordinator created task")
        validate_task(task)

        return task

    
    def pass_task(self, task: Task, receiver: str) -> Task:
        """
        Transfer task ownership to another agent and record the handoff.
        """

        validate_task(task)

        if task.status == "approved":
            raise ValueError("Approved tasks cannot be passed again")

        if not isinstance(receiver, str) or not receiver.strip():
            raise ValueError("Receiver cannot be empty")

        # During initial delegation, the Coordinator owns the task.
        # After execution, the current receiver is the current owner.
        if task.status == "created":
            current_owner = task.sender
        else:
            current_owner = task.receiver

        task.sender = current_owner
        task.receiver = receiver
        task.status = "assigned"

        task.log(
            f"Task handed off: {current_owner} -> {receiver}"
        )

        return task


class Worker:
    """
    Executes an assigned task and produces a structured result.
    """

    def execute(self, task: Task) -> Task:
        validate_task(task)

        if task.receiver != "worker":
            raise ValueError("Task is not assigned to worker")

        if task.status not in {"assigned", "rework"}:
            raise ValueError(
                f"Invalid worker state: {task.status}"
            )

        total = sum(task.data)
        average = total / len(task.data) if task.data else 0

        task.result = {
            "sum": total,
            "average": average,
            "worker": "worker"
        }

        task.status = "completed"
        task.log("Worker completed task")

        return task


def handoff_to_reviewer(
    coordinator: Coordinator,
    task: Task
) -> Task:
    """
    Pass a completed task from the Worker to the Reviewer.
    """

    if task.status != "completed":
        raise ValueError(
            "Only completed tasks can be handed off"
        )

    return coordinator.pass_task(task, "reviewer")


class Reviewer:
    """
    Validates completed worker results and approves or rejects them.
    """

    def review(self, task: Task) -> bool:
        validate_task(task)

        # A task handed to the Reviewer has status "assigned".
        if task.receiver != "reviewer" or task.status != "assigned":
            raise ValueError(
                "Only tasks assigned to the Reviewer can be reviewed"
            )

        if not task.result:
            raise ValueError("Task has no result to review")

        expected_sum = sum(task.data)
        actual_sum = task.result.get("sum")

        if actual_sum == expected_sum:
            task.status = "approved"
            task.feedback = "Result is correct."
            task.log("Reviewer approved result")
            return True

        task.status = "rework"
        task.feedback = (
            f"Expected sum {expected_sum}, received {actual_sum}."
        )
        task.log("Reviewer rejected result")
        return False


def resolve_conflict(
    task: Task,
    result_a: dict,
    result_b: dict
) -> str:
    """
    Compare two worker results and route conflicting results to rework.
    """

    if not isinstance(result_a, dict) or not isinstance(result_b, dict):
        raise TypeError("Worker results must be dictionaries")

    if result_a == result_b:
        task.result = result_a.copy()
        task.log("No conflict: worker results match")
        return "no-conflict"

    task.feedback = (
        f"Conflict detected: Worker-A={result_a}, "
        f"Worker-B={result_b}"
    )

    task.status = "rework"
    task.log("Coordinator routed conflicting results for resolution")

    return "rework"
