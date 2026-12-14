# Architecture

## Product goal

A small Python building block for developers composing agent workflows without committing to a particular AI provider.

## Foundation (implemented)

- Task: a named callable with a single input and output.
- Workflow: synchronous, sequential composition; tasks are captured at construction.
- TaskExecutionError: identifies a failed task and preserves the original exception.
- Public package API: Task, Workflow, TaskExecutionError, TaskReport, ExecutionReport.

Data flow: input -> Task A -> Task B -> output. A failure stops execution. Tasks are ordinary Python code, not sandboxed. Only run trusted task functions.

## Execution tracking (implemented)

The opt-in Workflow.run_with_report(value) returns (output, ExecutionReport). Workflow.run(value) preserves its value-only behavior and does not read the clock or collect report metadata.

ExecutionReport is frozen and contains the overall status, elapsed seconds, and an immutable tuple of TaskReport objects. Each TaskReport contains a zero-based index, name, status (succeeded, failed, skipped), elapsed seconds or None for skipped tasks, and exception type name for a failed task. Index distinguishes duplicate task names. Timing uses a monotonic performance counter; total time includes runner overhead and need not equal the sum of task durations.

Task failures still raise TaskExecutionError with the original exception chained; a tracked failure attaches its report to error.report and identifies subsequent tasks as skipped. Ordinary run() failures have error.report set to None. BaseException interruptions such as KeyboardInterrupt propagate without a completed report.

The report contains no task payloads, exception messages, or tracebacks. Task names and exception class names are retained; users must avoid sensitive names. Chained exceptions can still carry sensitive details and should not be logged indiscriminately. Reports are in-memory only; no automatic logging, telemetry or persistence is provided.

## Next milestones (proposed)

Compare existing workflow libraries and validate a concrete developer need before expanding scope. Candidate improvements include async execution, retry policies, serialization, and model adapters. These are not commitments.

## Validation

Acceptance criteria include predictable execution order, value propagation, empty workflow behavior, input validation, workflow reuse, failure isolation, report immutability, deterministic timing, skipped task metadata, and absence of payload capture. Tests use local functions and need no API credentials. Timing tests replace the clock rather than sleeping.
