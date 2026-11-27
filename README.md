# Topic 9 – Task Passing Assessment

## Project Overview

This project demonstrates task passing and delegation in a multi-agent system. It implements a structured task workflow in which a Coordinator creates and assigns a task to a Worker, the Worker processes the task and returns a structured result, and a Reviewer evaluates the result before approving or rejecting it.

The example task calculates the sum and average of a list of numeric values. The implementation also records task history and includes conflict detection for comparing results from two workers.

## Learning Objectives

- Represent work using a structured task model.
- Validate task information before delegation.
- Pass tasks between agents while recording ownership changes.
- Execute assigned work and return structured results.
- Review worker output and approve or reject it.
- Detect conflicting results and route them for rework.
- Maintain a history of task lifecycle events.

## Project Structure

```text
Task_Passing_Assessment/
│
├── main.py
├── task_passing.py
├── test_task_passing.py
├── requirements.txt
├── .gitignore
│
└── outputs/
    └── final_task.json
```

The `.venv`, `__pycache__`, and `.pytest_cache` directories are local development artifacts and are excluded from Git.

## Technologies Used

- Python 3.13
- Dataclasses
- Python type hints
- JSON
- pathlib
- pytest

## Agent Responsibilities

### 1. Coordinator

The Coordinator creates structured tasks, validates them, and delegates them to the appropriate agent. It records sender and receiver information and logs each handoff in the task history.

### 2. Worker

The Worker receives an assigned task and calculates the sum and average of the supplied numeric data. It stores the result in a structured dictionary, updates the task status to `completed`, and records the execution event.

### 3. Reviewer

The Reviewer checks the completed task result. If the calculated sum matches the expected sum, the task is approved. Otherwise, the task is rejected and marked for rework with feedback.

## Task Lifecycle

1. The Coordinator creates a task with an ID, objective, input data, and expected output.
2. The Coordinator delegates the task to the Worker.
3. The Worker calculates the sum and average.
4. The completed task is handed over to the Reviewer.
5. The Reviewer checks the result and approves or rejects it.
6. Each important lifecycle event is recorded in the task history.
7. The final task is exported as JSON evidence.

## Conflict Detection

The `resolve_conflict()` function compares two worker result dictionaries.

- If both results match, the result is stored and the function returns `no-conflict`.
- If the results differ, the task is marked for `rework`, feedback describing the conflict is recorded, and the function returns `rework`.

This implementation detects and routes conflicting results; it does not automatically determine which worker's result is correct.

## Example Execution

Input:

```python
[10, 20, 30]
```

Expected calculation:

```text
Sum: 60
Average: 20.0
```

The final task result contains:

```json
{
    "sum": 60,
    "average": 20.0,
    "worker": "worker"
}
```

The successful workflow ends with the task status set to `approved`.

## Installation and Setup

Open Command Prompt and navigate to the project directory:

```cmd
cd /d E:\Tayana_Projects\Multi_Agent_Systems\Task_Passing_Assessment
```

Activate the existing virtual environment:

```cmd
.venv\Scripts\activate
```

Install the required dependency:

```cmd
pip install -r requirements.txt
```

## Run the Project

Execute the main workflow:

```cmd
python main.py
```

The program displays task creation, delegation, worker execution, reviewer handoff, approval, and task history.

The generated evidence is saved to:

```text
outputs/final_task.json
```

## Run Tests

Execute the test suite:

```cmd
python -m pytest -v
```

Or use the compact output:

```cmd
python -m pytest -q
```

### Test Coverage

The test suite contains 10 test cases:

| Test Case | Description |
|---|---|
| TC-01 | Task creation |
| TC-02 | Task validation |
| TC-03 | Task delegation |
| TC-04 | Worker execution |
| TC-05 | Handoff to Reviewer |
| TC-06 | Reviewer approval |
| TC-07 | Reviewer rejection |
| TC-08 | Conflict detection |
| TC-09 | Matching worker results |
| TC-10 | Task history |

### Test Results

**Verified result: 10 passed**

All 10 implemented test cases passed in the local Python environment.

## Generated Evidence

The project generates `outputs/final_task.json`, containing the final task information, including:

- Task ID, sender, and receiver
- Objective and input data
- Expected output
- Final result
- Final task status
- Reviewer feedback
- Task execution history

## Reflection

Working on this assessment helped me understand how tasks can be structured and transferred between specialized agents in a multi-agent system. I learned that task passing requires more than simply sending instructions from one component to another. A task needs a clear objective, an assigned receiver, input data, an expected output, and a status that represents its current stage.

Implementing the Coordinator, Worker, and Reviewer helped me understand the responsibilities of each agent. The Coordinator manages task creation and delegation, the Worker performs the assigned computation, and the Reviewer checks the returned result before approval. This separation made the workflow easier to understand, test, and maintain.

I also learned the importance of tracking task ownership and maintaining a history of handoffs. Recording events makes the workflow more transparent and helps identify where a task was created, executed, and reviewed. Implementing structured results using dictionaries and exporting the final task as JSON provided a practical way to inspect the outcome.

The conflict detection exercise was useful for understanding how multiple workers can produce different results and why conflicting outputs should not be accepted without further review. The rework status provides a clear indication that a result needs attention.

Finally, writing pytest test cases improved my understanding of validating individual stages of an agent workflow. Testing successful execution, reviewer rejection, matching results, and conflicting results helped verify the implemented behavior. Overall, this assessment strengthened my understanding of task delegation, agent responsibilities, structured communication, validation, and traceability in multi-agent systems.

## Conclusion

The Task Passing Assessment implements a complete example of structured task delegation between a Coordinator, Worker, and Reviewer. It demonstrates task validation, execution, review, approval or rejection, conflict detection, history tracking, JSON evidence generation, and automated testing.