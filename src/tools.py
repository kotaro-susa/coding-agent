import subprocess
from pathlib import Path

from pydantic_ai import Agent

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def register_tools(agent: Agent) -> None:
    """Register tools on the given agent."""

    @agent.tool_plain
    def run_unit_tests() -> str:
        """Run unit tests using pytest."""
        result = subprocess.run(
            ["uv", "run", "pytest", "-xvs", "tests/"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )

        return f"""
exit_code: {result.returncode}

stdout:
{result.stdout}

stderr:
{result.stderr}
"""
