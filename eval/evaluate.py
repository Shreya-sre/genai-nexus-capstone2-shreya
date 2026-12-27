"""Convenience wrapper for the project's evaluation runner."""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCORING_SCRIPT = PROJECT_ROOT / "data" / "score.py"


def main():
    result = subprocess.run(
        [sys.executable, str(SCORING_SCRIPT), *sys.argv[1:]],
        cwd=PROJECT_ROOT,
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())