# Agent Workflow Toolkit

A lightweight, modular Python toolkit for building AI agent workflows.

**Status:** Early development (0.1.0). Not yet production-ready or published to PyPI.

The initial goal is to provide a small, provider-independent way to compose Python functions into sequential workflows. No AI API key or external runtime dependency is needed.

## Quick start

Requires Python 3.10 or newer.

```sh
git clone https://github.com/shindepratish/agent-workflow-toolkit.git
cd agent-workflow-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python examples/basic_workflow.py
python -m pytest
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

```python
from agent_workflow import Task, Workflow

workflow = Workflow([
    Task("normalize", lambda text: text.strip().lower()),
    Task("summarize", lambda text: {"text": text, "words": len(text.split())}),
])
print(workflow.run("  Hello world  "))
# {'text': 'hello world', 'words': 2}
```

Each task receives the preceding task's output. An empty workflow returns its input. If a task raises an exception, execution stops and a TaskExecutionError identifies the failed task; the original exception is preserved as its cause.

## Execution tracking

Opt in to per-run status and elapsed time:

```python
output, report = workflow.run_with_report("  Hello world  ")
print(report.status)  # succeeded
for task in report.tasks:
    print(task.index, task.name, task.status, task.elapsed_seconds)
```

On failure, the same exception behavior is preserved, with a partial execution report attached:

```python
from agent_workflow import TaskExecutionError

def fail(value):
    raise ValueError("invalid request")

broken = Workflow([Task("validate", fail), Task("later", str)])
try:
    broken.run_with_report("input")
except TaskExecutionError as error:
    print(error.report.status)  # failed
    print(error.report.tasks[0].error_type)  # ValueError
    print(error.report.tasks[1].status)  # skipped
```

Export a report as JSON-ready data, or straight to a string, with no extra dependency:

```python
output, report = workflow.run_with_report("input")
report.to_dict()   # {'status': 'succeeded', 'elapsed_seconds': 0.5, 'tasks': [...]}
report.to_json()   # the same as one JSON string; to_json(indent=2) pretty-prints
```

Each task is `{"index", "name", "status", "elapsed_seconds", "error_type"}`. A skipped task and a succeeded one both have `error_type: null`, and a skipped task has `elapsed_seconds: null`. An empty workflow exports `"tasks": []`. The export contains only what the dataclasses hold — no inputs, outputs, exception messages or tracebacks.

Reports are immutable and contain task names, positions, statuses, elapsed seconds, and exception type names for failed tasks. Skipped tasks have no elapsed time. Inputs, outputs, exception messages and tracebacks are not included in reports. Keep secrets out of task names; the original chained exception can contain sensitive data. The library does not automatically log or export reports. The original `run()` method does not collect reports.

## Scope

The toolkit supports synchronous sequential execution and optional in-memory execution reports. Async execution, retries, persistent state, model adapters and branching are potential future work, not current features.

See [architecture](docs/architecture.md) and [contributing](CONTRIBUTING.md). Contributions should solve real problems, include relevant tests, and be independently reviewed.

MIT licensed. See [LICENSE](LICENSE).
