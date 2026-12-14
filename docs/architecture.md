# Architecture

## Product goal

A small Python building block for developers composing agent workflows without committing to a particular AI provider.

## Foundation (implemented)

- Task: a named callable with a single input and output.
- Workflow: synchronous, sequential composition; tasks are captured at construction.
- TaskExecutionError: identifies a failed task and preserves the original exception.
- Public package API: Task, Workflow, TaskExecutionError.

Data flow: input -> Task A -> Task B -> output. A failure stops execution. Tasks are ordinary Python code, not sandboxed. Only run trusted task functions.

## Next milestone (proposed, not implemented)

Explore a per-run execution report with task status, elapsed time, and failure metadata. Avoid recording inputs, outputs or secrets by default. Validate with deterministic tests and a realistic example.

Later candidates include async execution, retry policies and model adapters. These are not commitments. Compare existing workflow libraries and validate a concrete developer need before expanding scope.

## Validation

The initial acceptance criteria are predictable execution order, value propagation, empty workflow behavior, input validation, workflow reuse and failure isolation. The tests use local functions and need no API credentials.
