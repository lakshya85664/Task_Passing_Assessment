
import json
from dataclasses import asdict
from pathlib import Path

from task_passing import (
    Coordinator,
    Worker,
    Reviewer,
    handoff_to_reviewer,
)


def main():
    print("=" * 60)
    print("TOPIC 9 - TASK PASSING ASSESSMENT")
    print("=" * 60)

    # Initialize agents
    coordinator = Coordinator()
    worker = Worker()
    reviewer = Reviewer()

    # 1. Coordinator creates a task
    print("\n[1] COORDINATOR: Creating task")

    task = coordinator.create_task(
        task_id="T-001",
        data=[10, 20, 30]
    )

    print("Task created:", task.task_id)
    print("Objective:", task.objective)
    print("Input data:", task.data)

    # 2. Coordinator delegates task to Worker
    print("\n[2] COORDINATOR: Delegating task")

    coordinator.pass_task(task, "worker")

    print("Sender:", task.sender)
    print("Receiver:", task.receiver)
    print("Status:", task.status)

    # 3. Worker executes the task
    print("\n[3] WORKER: Executing task")

    worker.execute(task)

    print("Worker result:", task.result)
    print("Status:", task.status)

    # 4. Worker hands completed task to Reviewer
    print("\n[4] HANDOFF: Passing task to Reviewer")

    handoff_to_reviewer(coordinator, task)

    print("Sender:", task.sender)
    print("Receiver:", task.receiver)
    print("Status:", task.status)

    # 5. Reviewer evaluates the result
    print("\n[5] REVIEWER: Reviewing result")

    approved = reviewer.review(task)

    print("Approved:", approved)
    print("Feedback:", task.feedback)
    print("Final status:", task.status)

    # 6. Display task history
    print("\n[6] TASK HISTORY")

    for index, event in enumerate(task.history, start=1):
        print(f"{index}. {event}")

    # 7. Save final task evidence
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "final_task.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(asdict(task), file, indent=4)

    print("\n[7] EVIDENCE")
    print("Final task saved to:", output_file)

    print("\n" + "=" * 60)
    print("WORKFLOW COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()
