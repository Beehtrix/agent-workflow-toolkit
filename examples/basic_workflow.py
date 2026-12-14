"""Run a small tracked workflow without any AI service or credentials."""

from agent_workflow import Task, Workflow


def main():
    workflow = Workflow([
        Task("normalize", lambda text: text.strip().lower()),
        Task("summarize", lambda text: {"text": text, "words": len(text.split())}),
    ])
    output, report = workflow.run_with_report("  Hello world  ")
    print(output)
    print(f"Workflow: {report.status} ({report.elapsed_seconds:.6f}s)")
    for task in report.tasks:
        print(f"{task.index}: {task.name} — {task.status}")


if __name__ == "__main__":
    main()
