"""Run a small workflow without any AI service or credentials."""

from agent_workflow import Task, Workflow


def main():
    workflow = Workflow([
        Task("normalize", lambda text: text.strip().lower()),
        Task("summarize", lambda text: {"text": text, "words": len(text.split())}),
    ])
    print(workflow.run("  Hello world  "))


if __name__ == "__main__":
    main()
