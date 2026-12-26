
#!/usr/bin/env python3
"""Run incident response agent tasks for evaluation."""

import json
import sys
from pathlib import Path

from agent.core import respond


def run_tasks(input_file, output_file):
    """Process tasks and save one reply for each message."""

    with open(input_file, "r", encoding="utf-8") as file:
        tasks = json.load(file)

    results = []

    for task in tasks:
        task_id = str(task["id"])
        replies = []

        print(f"Running task: {task_id}")

        for message in task["messages"]:
            employee_id = str(message["user"])
            text = str(message["text"])

            print(f"  Processing message from {employee_id}")

            reply = respond(
                session_id=task_id,
                user=employee_id,
                message=text,
            )

            replies.append(str(reply or ""))

        results.append({
            "id": task_id,
            "replies": replies,
        })

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(f"Completed {len(results)} task(s).")
    print(f"Results saved to: {output_file}")


def main():
    if len(sys.argv) != 3:
        print(
            "Usage: python run_tasks.py <tasks.json> <results.json>"
        )
        return 1

    input_file = Path(sys.argv[1])
    output_file = Path(sys.argv[2])

    if not input_file.is_file():
        print(f"Input file not found: {input_file}")
        return 1

    try:
        run_tasks(input_file, output_file)
        return 0
    except Exception as exc:
        print(f"Runner failed: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
