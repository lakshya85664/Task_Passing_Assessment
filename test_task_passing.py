
import pytest

from task_passing import (
    Task,
    Coordinator,
    Worker,
    Reviewer,
    validate_task,
    handoff_to_reviewer,
    resolve_conflict,
)


@pytest.fixture
def setup_agents():
    return Coordinator(), Worker(), Reviewer()


# TC-01: Task creation
def test_task_creation():
    coordinator = Coordinator()
    task = coordinator.create_task("T-001", [10, 20, 30])

    assert task.task_id == "T-001"
    assert task.status == "created"
    assert task.sender == "coordinator"


# TC-02: Task validation
def test_task_validation():
    task = Task(
        "T-002", "coordinator", "worker",
        "Calculate sum and average",
        [10, 20, 30], "sum and average"
    )

    assert validate_task(task) is None


# TC-03: Task delegation
def test_task_delegation():
    coordinator = Coordinator()
    task = coordinator.create_task("T-003", [10, 20, 30])

    coordinator.pass_task(task, "worker")

    assert task.sender == "coordinator"
    assert task.receiver == "worker"
    assert task.status == "assigned"


# TC-04: Worker execution
def test_worker_execution():
    coordinator = Coordinator()
    worker = Worker()

    task = coordinator.create_task("T-004", [10, 20, 30])
    coordinator.pass_task(task, "worker")
    worker.execute(task)

    assert task.result["sum"] == 60
    assert task.result["average"] == 20.0
    assert task.status == "completed"


# TC-05: Handoff to Reviewer
def test_handoff_to_reviewer():
    coordinator = Coordinator()
    worker = Worker()

    task = coordinator.create_task("T-005", [10, 20, 30])
    coordinator.pass_task(task, "worker")
    worker.execute(task)
    handoff_to_reviewer(coordinator, task)

    assert task.sender == "worker"
    assert task.receiver == "reviewer"
    assert task.status == "assigned"


# TC-06: Reviewer approval
def test_reviewer_approval():
    coordinator = Coordinator()
    worker = Worker()
    reviewer = Reviewer()

    task = coordinator.create_task("T-006", [10, 20, 30])
    coordinator.pass_task(task, "worker")
    worker.execute(task)
    handoff_to_reviewer(coordinator, task)

    assert reviewer.review(task) is True
    assert task.status == "approved"


# TC-07: Reviewer rejection
def test_reviewer_rejection():
    coordinator = Coordinator()
    worker = Worker()
    reviewer = Reviewer()

    task = coordinator.create_task("T-007", [10, 20, 30])
    coordinator.pass_task(task, "worker")
    worker.execute(task)

    task.result["sum"] = 55

    handoff_to_reviewer(coordinator, task)

    assert reviewer.review(task) is False
    assert task.status == "rework"


# TC-08: Conflict detection
def test_conflict_detection():
    coordinator = Coordinator()
    task = coordinator.create_task("T-008", [10, 20, 30])

    result_a = {"sum": 60, "average": 20.0}
    result_b = {"sum": 55, "average": 18.33}

    outcome = resolve_conflict(task, result_a, result_b)

    assert outcome == "rework"
    assert task.status == "rework"


# TC-09: Matching results
def test_matching_results():
    coordinator = Coordinator()
    task = coordinator.create_task("T-009", [10, 20, 30])

    result_a = {"sum": 60, "average": 20.0}
    result_b = {"sum": 60, "average": 20.0}

    outcome = resolve_conflict(task, result_a, result_b)

    assert outcome == "no-conflict"
    assert task.result == result_a


# TC-10: Task history
def test_task_history():
    coordinator = Coordinator()
    worker = Worker()

    task = coordinator.create_task("T-010", [10, 20, 30])
    coordinator.pass_task(task, "worker")
    worker.execute(task)

    assert len(task.history) >= 3
    assert "Worker completed task" in task.history
