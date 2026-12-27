
#!/usr/bin/env python3
"""Interactive command-line chat for the incident response agent."""

import argparse
import uuid

from agent.core import respond


def main():
    parser = argparse.ArgumentParser(
        description="Chat with the Veldra incident response agent."
    )

    parser.add_argument(
        "--user",
        required=True,
        help="Veldra employee ID (for example, E1001).",
    )

    args = parser.parse_args()

    session_id = f"chat-{uuid.uuid4().hex[:8]}"

    print("Veldra Incident Response Agent")
    print(f"Employee: {args.user}")
    print("Type 'exit' or 'quit' to end the conversation.")
    print("-" * 50)

    while True:
        try:
            message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChat ended.")
            break

        if message.lower() in {"exit", "quit"}:
            print("Chat ended.")
            break

        if not message:
            continue

        reply = respond(
            session_id=session_id,
            user=args.user,
            message=message,
        )

        print(f"\nAgent: {reply}")


if __name__ == "__main__":
    main()
