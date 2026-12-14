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

## Scope

The foundation supports synchronous sequential execution only. Async execution, retries, structured execution traces, persistent state, model adapters and branching are potential future work, not current features.

See [architecture](docs/architecture.md) and [contributing](CONTRIBUTING.md). Contributions should solve real problems, include relevant tests, and be independently reviewed.

MIT licensed. See [LICENSE](LICENSE).
